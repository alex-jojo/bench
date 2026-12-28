# Map and Publish Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one original posting per row with its period, store, source account, and signed amount by mapping lines and publishing when the worksheet meets the target.

## Possible Strategies
1. **Load the account dictionary** to ensure mapping tools (e.g., `map_lines`) can associate source accounts with reporting lines.
2. **Expand the store group** to unlock `store_expanded` and ensure period/store details are available for mapping.
3. **Map lines** to assign reporting lines to original postings, ensuring period, store, and source account details are correctly linked.
4. **Publish** when the worksheet contains `source_rows` with all required fields (period, store, source account, signed amount).

## Retrieved Lessons
- **`load_dictionary` is required** to enable `map_lines` (dependency-r05-r05, dependency-r05-r01).
- **`expand_store` is necessary** to provide store-specific details for mapping (dependency-r05-r08, dependency-r05-r05).
- **`map_lines` must be applied** after expansion to ensure correct associations (dependency-r05-r05).
- **Publication requires all deliverable fields** to be present in `source_rows` (dependency-r05-r20).

## Execution Checklist
1. **Check for `dictionary_attached`**: If missing, apply `load_dictionary`.
2. **Expand `store`**: Use `expand_store` to generate `store_expanded`.
3. **Map lines**: Apply `map_lines` to assign reporting lines to original postings.
4. **Verify `source_rows`**: Ensure period, store, source account, and signed amount are present.
5. **Publish**: Submit the worksheet when all criteria are met.

## Cautions
- **Do not skip `load_dictionary`** if `map_lines` is required, as it is a prerequisite for mapping.
- **Ensure `store_expanded` is available** before mapping to link store details.
- **Publication is final**: Once published, the order ends. Only proceed if all deliverable fields are present.
- **Work units are limited**: Use resources efficiently to avoid exceeding the allowed work units (2).
- **Check for missing outputs**: If `source_rows` are missing, reapply necessary expansions or mappings.

Current observations and environment feedback always override this skill.