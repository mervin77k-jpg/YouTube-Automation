---
name: external-asset-handoff
description: 'Estimate unique assets, export standalone prompts and validate an externally generated batch.'
---

# External Asset Handoff

Load the project master context, standing instructions and current episode checkpoint before working. Read the workflow and output contracts when handing off to another stage.

Use the Gate C script and approved visual plan. Count unique stills and motion graphics separately, record shot uses and reuse, and exclude cleared existing media and held shots from generation totals. Write a complete standalone prompt per asset with an exact filename, and an aligned CSV manifest. Add clean narration text and direction. Accept a folder or ZIP with stable filenames. Validate the returned media with scripts/check_intake.py and manually verify media properties, provenance and coverage before editing. Hold missing, duplicate, ambiguous or unapproved items. Never call a media provider in this route.

Use non-graphic, evidence-led treatment. Do not provide instructions for reproducing violence, invent evidence, or imply undocumented guilt. Save actual outputs and record the next checkpoint before stopping.
