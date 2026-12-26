# Work Order Aggregation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Work Order Data Aggregation: Generate store_totals by expanding groups, mapping source rows to reporting lines, and aggregating by period, store, and reporting line.

## Possible Strategies
1. Expand account, period, and store groups to unlock source data and grouping keys
2. Map source rows to reporting lines using dictionary definitions
3. Aggregate mapped data by period, store, and reporting line
4. Verify resource constraints during processing

## Retrieved Lessons
- **work-order-processing-abstract**: Structured processing workflow with output dependency management
- **dependency-r01-r05**: Source-to-reporting-line mapping as prerequisite for aggregation
- **dependency-r01-r08**: Account expansion as initial step for data accessibility
- **dependency-r01-r20**: Period-store-total delivery pattern validation

## Execution Checklist
1. **Check available outputs** using `inspect` to confirm presence of `base_worksheet` and absence of required outputs (`store_totals`, `mapped_rows`, etc.)
2. **Expand account group** (`expand_account`) to unlock `source_rows` (prerequisite for mapping)
3. **Expand period and store groups** (`expand_period`, `expand_store`) to provide grouping keys for aggregation
4. **Map source rows to reporting lines** (`map_lines`) using dictionary definitions (requires `source_rows` availability)
5. **Aggregate data** (`aggregate`) by period, store, and reporting line to produce `store_totals`
6. **Publish** when `store_totals` meets deliverable signature requirements (period, store, reporting line, signed total)

## Cautions
- Single-use operations may void candidates if reused
- Work unit exhaustion prevents late-stage processing (7 units available)
- Expansion operations must follow dependency order (account → mapping → aggregation)
- Publication requires exact output signature match (period, store, reporting line, signed total)
- Avoid unnecessary expansions (e.g., period/store without aggregation requirement)

Current observations and environment feedback always override this skill.