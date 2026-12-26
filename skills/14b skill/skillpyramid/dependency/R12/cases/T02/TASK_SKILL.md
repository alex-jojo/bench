# Dictionary Attachment Protocol

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-attachment-verification task to ensure the worksheet contains the required account dictionary attachment (dictionary_attached) for batch processing.

## Possible Strategies
Follow the structured workflow: 
1. Validate base_worksheet availability
2. Check dictionary attachment status via inspection
3. Execute load_dictionary if needed
4. Confirm output presence
5. Finalize with publish

## Retrieved Lessons
- **dependency-r12-r19** confirms `load_dictionary` is the only path to produce `dictionary_attached` (no other tool generates this output)
- **dependency-r12-r12** establishes prerequisite validation: dictionary must be available before attachment (inspect first)
- **structured-data-processing-workflow** provides modular sequencing pattern for data operations

## Execution Checklist
1. [Inspect] Verify `base_worksheet` is present in starting_stock
2. [Inspect] Check if `dictionary_attached` is already in available_outputs
3. If missing: [Load Dictionary] Execute `load_dictionary` to attach account dictionary
4. [Verify] Confirm `dictionary_attached` appears in available_outputs
5. [Publish] Submit worksheet using `publish` when deliverable is complete

## Cautions
- Never call `load_dictionary` without confirming dictionary availability (may void candidate)
- Avoid redundant expansions (expand_account/store/period are unnecessary here)
- Monitor work_units: this task requires only 1 call (load_dictionary) + 1 publish
- Base_worksheet must remain unmodified throughout the process

Current observations and environment feedback always override this skill.