"""Check the manifest and batch structure without extracting archives."""
import argparse
import csv
import io
from pathlib import Path, PurePosixPath
import sys
from zipfile import BadZipFile, ZipFile

EXTENSIONS = {
    "still": {".png", ".jpg", ".jpeg", ".webp"},
    "motion": {".mp4", ".mov", ".webm"},
    "narration": {".wav", ".mp3", ".m4a"},
}
FOLDERS = {"still": "stills", "motion": "motion", "narration": "audio"}
COLUMNS = {"asset_id", "kind", "path", "shot_ids", "required", "rights_status"}


def safe_path(value):
    path = PurePosixPath(value)
    return (
        bool(value) and not path.is_absolute()
        and not any(mark in value for mark in ("\\", ":", "\x00"))
        and all(part not in {"", ".", ".."} for part in value.split("/"))
    )


def check(manifest, entries):
    errors = []
    inventory = {}
    for path, size in entries:
        if not safe_path(path):
            errors.append(f"Unsafe batch entry: {path!r}")
        key = path.casefold()
        if key in inventory:
            errors.append(f"Duplicate batch path: {path}")
        inventory[key] = (path, size)

    reader = csv.DictReader(io.StringIO(manifest), strict=True)
    headers = reader.fieldnames or []
    if not COLUMNS.issubset(headers) or len(headers) != len(set(headers)):
        return errors + ["Missing or repeated manifest columns"]
    ids, expected = set(), set()
    for number, row in enumerate(reader, 2):
        if None in row or any(row[column] is None for column in COLUMNS):
            errors.append(f"Row {number}: malformed CSV row")
            continue
        asset_id, kind, path = (row[field].strip() for field in ("asset_id", "kind", "path"))
        required = row["required"].strip()
        if not all((asset_id, row["shot_ids"].strip(), row["rights_status"].strip())):
            errors.append(f"Row {number}: missing ID, shot linkage or rights status")
        key = path.casefold()
        if asset_id.casefold() in ids or key in expected:
            errors.append(f"Row {number}: duplicate asset ID or expected path")
        ids.add(asset_id.casefold())
        expected.add(key)
        if required not in {"yes", "no"}:
            errors.append(f"Row {number}: required must be yes or no")
        if not (
            safe_path(path) and kind in EXTENSIONS
            and path.startswith(FOLDERS[kind] + "/")
            and PurePosixPath(path).suffix.lower() in EXTENSIONS[kind]
        ):
            errors.append(f"Row {number}: invalid path or media type for {asset_id}")
            continue
        found = inventory.get(key)
        if found is None:
            if required == "yes":
                errors.append(f"Missing required asset {asset_id}: {path}")
        elif found[0] != path or found[1] == 0:
            errors.append(f"Incorrect filename case or empty file for {asset_id}: {path}")

    if not ids:
        errors.append("Manifest contains no asset rows")
    for key, (path, _) in inventory.items():
        if key.split("/")[0] in FOLDERS.values() and key not in expected:
            errors.append(f"Unlisted media file: {path}")
    return errors


def inspect_batch(batch):
    if batch.is_dir():
        paths = list(batch.rglob("*"))
        if any(path.is_symlink() for path in paths):
            return ["Batch contains a symbolic link"]
        manifest = (batch / "manifest.csv").read_text(encoding="utf-8-sig")
        entries = [(path.relative_to(batch).as_posix(), path.stat().st_size)
                   for path in paths if path.is_file()]
        return check(manifest, entries)

    with ZipFile(batch) as archive:
        files = [item for item in archive.infolist() if not item.is_dir()]
        if any(((item.external_attr >> 16) & 0o170000) == 0o120000 for item in files):
            return ["Batch archive contains a symbolic link"]
        info = archive.getinfo("manifest.csv")
        if info.file_size > 10_000_000:
            return ["Manifest exceeds the 10 MB intake limit"]
        manifest = archive.read(info).decode("utf-8-sig")
        return check(manifest, [(item.filename, item.file_size) for item in files])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    args = parser.parse_args()
    try:
        errors = inspect_batch(args.batch)
    except (OSError, UnicodeError, csv.Error, KeyError, BadZipFile, RuntimeError) as exc:
        errors = [f"Batch could not be read: {exc}"]
    if errors:
        print("HOLD — batch structure requires attention")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS — batch structure. Verify media decoding, timings, rights and approvals separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
