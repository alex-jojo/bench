# Reporting Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings, ensuring all prerequisites are met.

## Possible Strategies
1. Verify `source_rows` availability via expansion if missing
2. Attach account dictionary via `load_dictionary`
3. Generate `account_index` using `index_accounts`
4. Apply `map_lines` to assign reporting lines
5. Confirm `mapped_rows` is available before publication

## Retrieved Lessons
- **dependency-r03-r17**: Account index must be generated before mapping operations
- **dependency-r03-r06**: Requires `load_dictionary` → `index_accounts` → `map_lines` sequence
- **dependency-r03-r15**: Both `source_rows` and `account_index` are required prerequisites for mapping

## Execution Checklist
1. [Inspect worksheet] Check if `source_rows` is in available_outputs
   - If missing: Apply `expand_period` to generate source rows
2. Apply `load_dictionary` to attach account dictionary
3. Apply `index_accounts` to generate account index
4. Apply `map_lines` to assign reporting lines to postings
5. [Inspect worksheet] Verify `mapped_rows` is available
6. Apply `publish` to submit the completed worksheet

## Cautions
- Avoid applying `map_lines` without both `source_rows` and `account_index` (will void candidate)
- Monitor work unit consumption (6 units available)
- Do not reuse `expand_account` or `expand_store` unless required for source rows
- If `dictionary_attached` is missing, `index_accounts` will fail

Current observations and environment feedback always override this skill.