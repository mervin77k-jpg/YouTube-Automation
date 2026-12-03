# Episode files and batch contract

Preserve one episode ID, stable scene IDs (SC001), shot IDs (SC001_SH01), narration segment IDs (SC001_N01), asset IDs and source/claim IDs. Preserve asset IDs when an asset is reused. Increment versions on replacement.

- research/ contains case_brief.md, source_ledger.csv, timeline.csv, claims.csv, people.csv.
- script/ contains script_draft.md, script_approved.md, scene_list.csv, claim_map.csv. Use decimal timing fields and source-linked claims.
- visuals/ contains visual_plan.md, style_guide.md, shot_list.csv, asset_manifest.csv and image_manifest.csv.
- handoff/ contains estimate.md, prompts.md, manifest.csv, narration.txt, pronunciation.md and intake_report.md.
- audio/ contains voice_manifest.csv. editing/ contains assembly_plan.csv, edit_notes.md, qa_checklist.md. exports/ holds verified output files.
- publishing/ contains thumbnail_brief.md, metadata.md, chapters.txt, credits_and_sources.md and publish_checklist.md.

## Return batch

Use a single folder or ZIP whose root contains manifest.csv and the media folders stills/, motion/ and audio/. Manifest columns are `asset_id,kind,path,shot_ids,required,rights_status`. Kind is still, motion or narration. Paths are relative POSIX paths. Use `yes` or `no` in required. Use pending for assets awaiting provenance. Record provider, terms, attribution and actual content approval separately in the episode asset manifest. For each still or motion row include a matching, self-contained prompt in the outbound prompt pack, with shot IDs, expected filename and style. Motion prompts specify duration, composition, movement, start/end states and exact sourced labels. A single audio track can cover several scenes, or use one file per segment.

Check required folders and files, case-insensitive duplicate IDs and paths, expected names, rights records, media encoding, dimensions, frame/duration and narration coverage. Use the included validator for structural checks. CapCut or a trusted local media probe can verify measured properties. Retiming uses actual narration while retaining the selected export target. Recheck the rough and final cuts against that target.
