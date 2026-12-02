# Dictionary Attachment and Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable when the required output `dictionary_attached` is achieved.

## Possible Strategies
1. Confirm the `dictionary_attached` output is not already present in `starting_stock`
2. Execute `load_dictionary` to attach the dictionary
3. Validate the `dictionary_attached` output is now available
4. Publish the worksheet once the required output is confirmed

## Retrieved Lessons
- **dependency-r12-r04**: When `dictionary_attached` is required and absent, `load_dictionary` must be used before publishing
- **dependency-r12-r19**: `load_dictionary` is mandatory for publication when the dictionary is not preloaded
- **dependency-r12-r01**: Direct expansion and publication can work, but dictionary attachment is required for this specific deliverable

## Execution Checklist
- Check available_outputs contains `dictionary_attached` (initially missing)
- Execute `load_dictionary` (costs 1 call and 1 work unit)
- Verify `dictionary_attached` appears in available_outputs after loading
- Execute `publish` (costs 1 call, 0 work units) when required output is confirmed

## Cautions
- Ensure `load_dictionary` is performed before publication
- Confirm work units remain sufficient after operations (2 units available)
- Avoid unnecessary expansions like `expand_account` when dictionary attachment is the only requirement
- Do not attempt `aggregate` or `map_lines` as they are unrelated to this deliverable

Current observations and environment feedback always override this skill.