# Ledger Close Processor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process ledger data to generate period-specific totals for stores and reporting lines using available tools and resources.

## Possible Strategies
1. Expand period and store groups to enable aggregation by period/store.
2. Map lines to source postings using existing account index and dictionary.
3. Aggregate mapped rows into store totals by period/store/reporting line.
4. Publish store_totals when ready.

## Retrieved Lessons
- **tool-based-output-publication**: Apply a tool (e.g., `aggregate`) to generate a required output (`store_totals`) and publish it.
- **dependency-r06-r20**: Preserve original data (e.g., `source_rows`) if required by the deliverable, though this task focuses on aggregated totals.
- **dependency-r06-r05**: Use `index_accounts` and `map_lines` to assign reporting lines, though this task prioritizes aggregation over mapping.

## Execution Checklist
1. **Expand period group** (`expand_period`) to enable period-based grouping.
2. **Expand store group** (`expand_store`) to enable store-based grouping.
3. **Map lines** (`map_lines`) using `account_index` and `store_expanded` to assign reporting lines.
4. **Aggregate** (`aggregate`) mapped rows by period, store, and reporting line to produce `store_totals`.
5. **Publish** (`publish`) when `store_totals` is present in `available_outputs`.

## Cautions
- **Resource constraints**: Limited work units (5) and release candidates (1) require prioritizing essential steps.
- **Prerequisite checks**: Ensure `period_expanded` and `store_expanded` are available before mapping/aggregation.
- **Avoid redundancy**: Do not re-expand groups already opened (e.g., `expand_account` is unnecessary here).
- **Publication trigger**: `publish` only when `store_totals` is explicitly generated, not when other outputs are present.

Current observations and environment feedback always override this skill.