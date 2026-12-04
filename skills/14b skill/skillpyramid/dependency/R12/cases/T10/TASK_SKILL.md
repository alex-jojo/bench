# Store Period Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate financial data by period, store, and reporting line to deliver store_totals output.

## Possible Strategies
1. Expand store and period groups to unlock source data
2. Map source rows to reporting lines using account index
3. Aggregate mapped data by period/store/reporting line
4. Verify resource constraints before final publish

## Retrieved Lessons
- Group expansion (store/period) is required to unlock source_rows (from dependency-r12-r20)
- Dictionary attachment is prerequisite for mapping (from dependency-r12-r10)
- Aggregation requires mapped_rows as prerequisite (from group-expansion-for-output-unlocking)

## Execution Checklist
1. **Expand store group** (expand_store) to unlock source_rows
   - Verifies: source_rows appears in available_outputs
   - Consumes: 1 work unit, 1 call

2. **Expand period group** (expand_period) to complete source data access
   - Verifies: source_rows remains available (no conflict)
   - Consumes: 1 work unit, 1 call

3. **Map source rows** (map_lines) to assign reporting lines
   - Verifies: mapped_rows appears in available_outputs
   - Consumes: 1 work unit, 1 call

4. **Aggregate data** (aggregate) by period/store/reporting line
   - Verifies: store_totals appears in available_outputs
   - Consumes: 1 work unit, 1 call

5. **Publish result** (publish) when store_totals is available
   - Verifies: Worksheet meets deliverable requirements
   - Consumes: 0 work units, 1 call

## Cautions
- Expanding groups consumes work units (total 4 units used in this workflow)
- Aggregation requires mapped_rows as prerequisite
- Must verify resource constraints (5 work units available, 7 calls remaining)
- Avoid applying operations after candidate voiding (single-use processing)
- Publication requires exactly store_totals in available_outputs

Current observations and environment feedback always override this skill.