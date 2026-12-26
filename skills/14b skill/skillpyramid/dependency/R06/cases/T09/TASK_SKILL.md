# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical worksheet processing to deliver `source_rows` containing original postings with period, store, source account, and signed amount details.

## Possible Strategies
1. Expand account, period, and store groups sequentially to unlock base data
2. Verify availability of `source_rows` after expansion
3. Publish when deliverable requirements are met

## Retrieved Lessons
- From **dependency-r06-r08**: Expanding account, period, and store groups in sequence reveals `source_rows` when deliverable requires original postings with contextual metadata
- From **hierarchical-worksheet-processing**: Group expansion order may affect data availability; verify output completeness before publishing

## Execution Checklist
1. **Expand Groups**: Apply `expand_account` → `expand_period` → `expand_store` to unlock nested data structures
2. **Verify Output**: Confirm `source_rows` appears in available_outputs after expansion
3. **Publish**: Submit worksheet using `publish` when `source_rows` meets deliverable requirements

## Cautions
- Avoid redundant expansions; each group expansion consumes 1 work unit
- Verify `source_rows` contains all required fields (period, store, account, amount) before publishing
- If `source_rows` remains unavailable after expansions, consider alternative paths involving `map_lines` or `index_accounts`
- Monitor work unit consumption (max 3 units available) and remaining calls (max 5)

Current observations and environment feedback always override this skill.