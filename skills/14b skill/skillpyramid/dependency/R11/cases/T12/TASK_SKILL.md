# Map Lines with Index and Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping for deliverables requiring `mapped_rows` with preserved year-end adjustment entries, using pre-attached dictionary and account index.

## Possible Strategies
1. Verify prerequisites (`dictionary_attached`, `account_index`, `source_rows`) are available
2. If `source_rows` are missing, expand period to unlock them
3. Use `map_lines` to assign reporting lines to source accounts
4. Publish when `mapped_rows` is produced

## Retrieved Lessons
- **dependency-r11-r06**: Confirmed `load_dictionary` and `index_accounts` are prerequisites for `map_lines`. In this case, both are already in starting_stock.
- **dependency-r11-r12**: Emphasized `load_dictionary` must precede `index_accounts`. This sequence is already satisfied in starting_stock.
- **dependency-r11-r10**: Validated `expand_period` unlocks `source_rows` when needed. Required here due to missing `source_rows` in initial observation.

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm `dictionary_attached` and `account_index` exist in starting_stock
   - Check if `source_rows` are available (initial observation shows they are missing)
2. **Unlock source rows**:
   - If `source_rows` are missing, call `expand_period` to generate them
3. **Map lines**:
   - Execute `map_lines` to assign reporting lines to original postings
4. **Validate output**:
   - Confirm `mapped_rows` is present in available_outputs
   - Ensure year-end adjustment entries are preserved
5. **Publish**:
   - Submit via `publish` when deliverable is complete

## Cautions
- Never call `index_accounts` without `dictionary_attached` (risk of voiding the order)
- Avoid unnecessary expansions (e.g., `expand_store` or `expand_account`) unless explicitly required by missing outputs
- If work units fall below 1, skip expansions and prioritize mapping
- Verify year-end adjustment entries remain intact after mapping

Current observations and environment feedback always override this skill.