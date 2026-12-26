

## Pre-Submission Validation
Before using the `publish` tool, explicitly verify that all required outputs specified in the task are present in `available_outputs`. If any are missing, complete the necessary processing steps to generate them.

## Processing Order Enforcement
For floor plan tasks, always execute: (1) wall extrusion, (2) door position resolution, (3) opening cuts, (4) floor slab construction in that sequence to ensure complete_model deliverable.

## Final Tool Output Requirement
The required deliverable is produced by the final tool in the processing sequence. Validate this output before submission.

## Prerequisite Steps
Resolve door positions and trace rooms before cutting openings. Weld endpoints to form a wall network before building wall footprints.
