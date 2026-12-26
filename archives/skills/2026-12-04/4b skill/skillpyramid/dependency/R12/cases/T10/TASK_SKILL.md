# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To deliver one signed total per period, store, and reporting line by sequentially expanding groups, mapping lines, and aggregating totals.

## Possible Strategies
1. Expand period and store groups to expose hierarchical structures.
2. Map lines using the account index and attached dictionary.
3. Aggregate totals by period and store using mapped data.
4. Publish the final output once all requirements are met.

## Retrieved Lessons
- **load_dictionary** must precede **map_lines** to ensure the dictionary is attached.
- **aggregate** produces **store_totals** when **mapped_rows** and grouping keys (store, period) are available.
- **publish** is triggered once **store_totals** is generated and meets deliverable criteria.

## Execution Checklist
- **Check**: Are `period_expanded` and `store_expanded` missing? If yes, expand them.
- **Action**: `expand_period` to expose period groups.
- **Action**: `expand_store` to expose store groups.
- **Check**: Is `dictionary_attached` present? (Already in starting stock)
- **Action**: `map_lines` to assign reporting lines using `account_index` and `dictionary_attached`.
- **Check**: Are `mapped_rows` and `store_expanded` available? (Assumed yes after previous steps)
- **Action**: `aggregate` to generate `store_totals` by period and store.
- **Action**: `publish` to submit the final worksheet.

## Cautions
- Missing prerequisites (e.g., unexpanded groups, unattached dictionaries) void the candidate.
- Single-use processing operations permanently void existing candidates if applied incorrectly.
- Follow the correct sequence to ensure dependencies are met.
- Resource constraints require precise tool ordering to minimize calls and work units.
- If `store_expanded` or `period_expanded` are already present, skip expansion steps.