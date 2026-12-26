# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Mapping with Prerequisite Validation to deliver `mapped_rows` by assigning reporting lines to source accounts.

## Possible Strategies
1. Validate group expansions and dictionary attachment prerequisites before executing mapping operations.
2. Use `load_dictionary` to ensure `dictionary_attached` is available.
3. Expand store groups to unlock `source_rows` if missing.
4. Apply `map_lines` after prerequisites are confirmed.
5. Publish once `mapped_rows` is available.

## Retrieved Lessons
- **group-expansion-and-prerequisite-validation**: Emphasizes validating group expansions and dictionary attachment prerequisites.
- **dependency-r08-r17**: Focuses on mapping for reporting lines, ensuring `dictionary_attached` is available before `map_lines`.
- **dependency-r08-r20**: Highlights mapping source rows for deliverable compliance, requiring group expansions and dictionary attachment.

## Execution Checklist
1. **Inspect** the worksheet to confirm missing prerequisites:
   - If `dictionary_attached` is missing, **load_dictionary** to attach the account dictionary.
   - If `store_expanded` is missing, **expand_store** to unlock `source_rows`.
2. **Verify** that `source_rows` is available in `available_outputs` after store expansion.
3. **Apply `map_lines`** to assign reporting lines to `source_rows`, producing `mapped_rows`.
4. **Avoid using `aggregate`** as it produces unrelated `store_totals` and voids the candidate.
5. **Publish** the worksheet once `mapped_rows` is available, ensuring no unnecessary operations are performed.

## Cautions
- Avoid redundant expansions that may consume work units.
- Ensure `dictionary_attached` is present before executing `map_lines`.
- Verify `source_rows` availability before mapping.
- Monitor remaining work units to prevent premature termination.
- Publication must occur only after `mapped_rows` is fully materialized.

Current observations and environment feedback always override this skill.