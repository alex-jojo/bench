# Generate Store Totals per Period and Store

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line by expanding necessary groups, indexing accounts, mapping lines, and aggregating data.

## Possible Strategies
1. **Load the account dictionary** to ensure proper account mapping.
2. **Index accounts** to link source accounts to supplier records.
3. **Expand period and store groups** to access detailed data.
4. **Map reporting lines** to original postings.
5. **Aggregate totals** using the `aggregate` tool to produce `store_totals`.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Apply the `aggregate` tool directly to generate `store_totals` when prerequisites are met.
- **dependency-r11-r17**: Map lines after indexing accounts to ensure accurate reporting line assignments.

## Execution Checklist
1. **Check if `dictionary_attached` is available**. If not, use `load_dictionary` to attach the account dictionary.
2. **Verify `account_index` is present**. If missing, execute `index_accounts`.
3. **Expand period group** using `expand_period` to access period-specific data.
4. **Expand store group** using `expand_store` to access store-specific data.
5. **Map lines** with `map_lines` to assign reporting lines to postings.
6. **Aggregate totals** using `aggregate` to produce `store_totals`.
7. **Publish** the worksheet once `store_totals` is available and all prerequisites are met.

## Cautions
- **Avoid reapplying completed operations**: Once a tool is used, it cannot be reapplied.
- **Prioritize work unit efficiency**: Minimize redundant steps to stay within resource limits.
- **Check for missing prerequisites**: Ensure all required outputs (e.g., `account_index`, `mapped_rows`) are available before proceeding.
- **Publication dependency**: `publish` is only valid when `store_totals` is explicitly generated.

Current observations and environment feedback always override this skill.