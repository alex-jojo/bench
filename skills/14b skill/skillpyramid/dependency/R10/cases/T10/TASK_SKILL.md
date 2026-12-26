# Index-Map-Aggregate for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals by mapping source rows to reporting lines and aggregating by period, store, and reporting line when the worksheet contains an account index and dictionary.

## Possible Strategies
Validate prerequisites → Expand account groups if needed → Map source rows to reporting lines → Aggregate by period/store/line → Publish when store_totals is complete.

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Ensure no prior operations void current candidates by inspecting available outputs and resources before executing any processing step.
- **dependency-r10-r07**: When account_index is available, proceed directly to map_lines and aggregate to produce store_totals.
- **dependency-r10-r10**: If source_rows are missing, expand_account must be executed before map_lines to satisfy prerequisites.

## Execution Checklist
1. **Inspect** the worksheet to confirm available outputs and remaining work units.
2. If `source_rows` is missing, execute **expand_account** to expose it (prerequisite for mapping).
3. Execute **map_lines** to assign reporting lines to source rows, producing `mapped_rows`.
4. Execute **aggregate** to generate `store_totals` by grouping on period, store, and reporting line.
5. Confirm `store_totals` exists in available_outputs.
6. Execute **publish** to submit the worksheet for delivery.

## Cautions
- Avoid reusing operations already performed by the supplier (e.g., if `store_totals` already exists).
- Ensure work_units ≥ 3 (for map_lines, aggregate, and publish) to avoid exhausting resources mid-process.
- Verify grouping keys (period, store, reporting line) match the deliverable requirements before aggregation.
- If `source_rows` is not available after expansion, skip mapping and aggregation to prevent voiding the candidate.

Current observations and environment feedback always override this skill.