# Source Posting Expansion Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a worksheet with original postings (source_rows) containing period, store, source account, and signed amount details for delivery.

## Possible Strategies
1. Expand store, period, and account groups to materialize their keys.
2. Load the account dictionary to enable mapping.
3. Map original postings to reporting lines using `map_lines`.
4. Verify `source_rows` are present and meet deliverable criteria.
5. Publish the worksheet when requirements are satisfied.

## Retrieved Lessons
- **Group Expansion**: Use `expand_store`, `expand_period`, and `expand_account` to unlock exposed groups (dependency-r09-r03, r09-r01).
- **Dictionary Loading**: `load_dictionary` is required to link accounts to supplier records (dependency-r09-r07).
- **Mapping Lines**: `map_lines` requires `source_rows` to be present (dependency-r09-r15).
- **Publication**: Submit the worksheet via `publish` once deliverable criteria are met (tool-based-data-expansion-mapping).

## Execution Checklist
1. **Expand Groups**: 
   - Call `expand_store` to generate `store_expanded`.
   - Call `expand_period` to generate `period_expanded`.
   - Call `expand_account` to generate `account_expanded`.
2. **Load Dictionary**: 
   - Call `load_dictionary` to attach the account dictionary.
3. **Map Lines**: 
   - Call `map_lines` to assign reporting lines to original postings (requires `source_rows` to be present).
4. **Verify Output**: 
   - Confirm `source_rows` are in `available_outputs` with required fields.
5. **Publish**: 
   - Call `publish` when `source_rows` meet the target criteria.

## Cautions
- Avoid reapplying already performed operations (e.g., reusing `expand_store`).
- Ensure expansions only open outermost groups.
- Check that `source_rows` contain period, store, source account, and signed amount.
- Use work units efficiently; avoid unnecessary steps.
- If `source_rows` are missing, verify that `map_lines` is not called prematurely.

Current observations and environment feedback always override this skill.