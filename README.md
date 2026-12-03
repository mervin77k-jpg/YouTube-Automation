# The Case Files production workflow

This repository rebuilds the Claude project for an evidence-led true-crime documentary channel. It contains ten reconstructed skill definitions, project instructions, a production workflow, import contracts, and a fictional batch example.

## Setup

1. Create a Claude project. Add [the master context](claude/The_Case_Files_Master_Context.md), [standing instructions](claude/standing_instructions.md), [workflow](claude/production_automation_workflow.md), [output contracts](claude/output_contracts.md), [YouTube checklist](claude/youtube_readiness.md), and [episode templates](claude/episodes/). Preserve their names. If project-wide custom instructions are available, have them tell Claude to load these project files for each episode.
2. Package each folder in [skills](skills/) separately and import it using the skills interface available on your Claude account. Verify one skill with a fictional prompt before installing the rest. If packaging local dependencies separately, make the supporting docs and validator available in the project workspace.
3. Connect only the project folders you intend Claude to use. Choose external still, motion and narration tools. Set up CapCut Desktop and confirm you can see the live editor. YouTube access is optional for delivery-only operation.
4. Run the [fictional example](examples/fictional-episode/README.md) before your first episode. The project documents define the pause and resume behavior.

## Commands

- `Start a Case Files episode. Target runtime: 7 minutes.`
- `Resume Case Files episode EP001. Here are my notes and the completed media batch.`

A recurring production run is optional and must be configured separately. CapCut editing stops until the creator can watch. Delivery stops for per-video authorization before any upload.

These files reconstruct the workflow from the project record. They are not a byte-for-byte export of the installed Claude skills. No live episode, media, account credentials or local user paths are included.

Run `python scripts/check_intake.py <episode-folder-or-zip>` for a batch structure check. A structural pass is independent of playback, rights and approvals.
