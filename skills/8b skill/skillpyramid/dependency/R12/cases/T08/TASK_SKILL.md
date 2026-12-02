# Year-End Adjustment Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line while preserving the year-end adjustment batch's separate entries.

## Possible Strategies
1. Load the account dictionary to enable mapping.
2. Map source rows to reporting lines using the dictionary.
3. Aggregate the mapped rows to produce store_totals.

## Retrieved Lessons
- **dependency-r12-r07**: The sequence `load_dictionary → map_lines → aggregate` is required to produce `store_totals`.
- **dependency-r12-r05**: `map_lines` can be applied directly after `load_dictionary` and `expand_period`, but since `expand_period` is already in starting_stock, it might be skipped.
- **dependency-r12-r09**: Expanding `period` is necessary for `index_accounts`, but if `account_index` is not required, this step might be omitted.

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary. Check if `dictionary_attached` is in available_outputs.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to source rows. Ensure `mapped_rows` is generated.
3. **Aggregate**: Use `aggregate` to produce `store_totals` from `mapped_rows`.
4. **Publish**: Submit the worksheet with `store_totals` once all prerequisites are met.

## Cautions
- Ensure `load_dictionary` is executed before `map_lines` to avoid missing prerequisites.
- Verify that `mapped_rows` includes all adjustment entries before aggregation.
- Monitor work units, as the `aggregate` operation consumes work units.
- Do not skip `expand_period` if `account_index` is required, but it's not in this case.

Current observations and environment feedback always override this skill.