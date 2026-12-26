# Reporting-line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data processing task to assign reporting lines to source accounts, producing "mapped_rows" as the required output.

## Possible Strategies
1. Load the account dictionary (`load_dictionary`) to link accounts to supplier records.
2. Expand the store group (`expand_store`) to access source rows for mapping.
3. Apply `map_lines` to assign reporting lines to source accounts.
4. Publish the worksheet once "mapped_rows" is generated.

## Retrieved Lessons
- **dependency-r05-r05**: Loading the dictionary and expanding the store are prerequisites for mapping lines. Store expansion enables access to source rows.
- **group-expansion-and-publication-pattern**: Follow the sequence of group expansion (store) followed by publication after mapping is complete.
- **dependency-r05-r03**: `expand_store` directly produces `store_expanded`, which is critical for mapping lines.

## Execution Checklist
1. **Check dictionary attachment**: If `dictionary_attached` is missing, call `load_dictionary`.
2. **Check store expansion**: If `store_expanded` is missing, call `expand_store`.
3. **Apply mapping**: Call `map_lines` to assign reporting lines to source accounts.
4. **Publish**: Call `publish` when "mapped_rows" is available in `available_outputs`.

## Cautions
- Missing prerequisites (e.g., `source_rows`) prevent mapping. Ensure `store_expanded` is available before calling `map_lines`.
- Single-use operations (e.g., `load_dictionary`, `expand_store`) cannot be reapplied once completed.
- If `map_lines` fails due to missing prerequisites, recheck expansion steps before retrying.
- Publication is only valid when "mapped_rows" is explicitly generated and the worksheet meets the deliverable criteria.

Current observations and environment feedback always override this skill.