# Map Lines with Prerequisite Expansions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data mapping with prerequisite expansions to deliver original postings with reporting lines assigned to source accounts (`mapped_rows`).

## Possible Strategies
Expand store/period groups to unlock `source_rows`, load the account dictionary, then apply `map_lines` to produce `mapped_rows`. Reuse existing outputs where possible to minimize calls.

## Retrieved Lessons
- **group-expansion-for-output-unlocking**: Expanding groups like `store` and `period` unlocks `source_rows`, a prerequisite for mapping.
- **dependency-r12-r05**: `load_dictionary` and `expand_period` are prerequisites for `map_lines`.
- **dependency-r12-r10**: Expanding `store` and `period` groups, followed by loading the dictionary, enables direct mapping to `mapped_rows`.

## Execution Checklist
1. **Check for missing prerequisites**: Inspect the worksheet to confirm `source_rows` and `dictionary_attached` are not already present.
2. **Expand store and period groups**: Use `expand_store` and `expand_period` to unlock `source_rows` (required for `map_lines`). Verify `source_rows` appears in `available_outputs`.
3. **Load account dictionary**: Apply `load_dictionary` to attach the dictionary. Confirm `dictionary_attached` is now available.
4. **Map original postings**: Use `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`. Verify this output is present.
5. **Publish deliverable**: Use `publish` to submit the worksheet once `mapped_rows` is confirmed.

## Cautions
- Expansions are single-use: applying `expand_*` tools after they’ve produced their output will void the candidate.
- Ensure `source_rows` is available before calling `map_lines`; otherwise, the operation will fail or consume resources unnecessarily.
- Monitor work unit consumption to avoid exhausting the 6-unit limit during expansion and mapping steps.
- If `account_expanded` or `account_index` are required in this configuration (not confirmed by evidence), they must be addressed before mapping.

Current observations and environment feedback always override this skill.