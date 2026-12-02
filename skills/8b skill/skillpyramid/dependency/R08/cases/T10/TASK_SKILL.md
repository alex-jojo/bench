# Deliver Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `store_totals` by expanding the store group, mapping reporting lines to original postings, aggregating totals by period/store, and publishing the final output.

## Possible Strategies
1. Expand the store group using `expand_store` (outermost group requirement)
2. Map reporting lines to source rows using `map_lines`
3. Aggregate mapped rows into store totals using `aggregate`
4. Publish the final `store_totals` output

## Retrieved Lessons
- **Expand-Group Pattern**: Use `expand_store` to unlock source rows needed for indexing (from `dependency-r08-r09`)
- **Mapping Dependency**: `map_lines` requires `account_index` and `dictionary_attached` (from `dependency-r08-r20`)
- **Aggregation Flow**: `aggregate` produces `store_totals` from `mapped_rows` (from `dependency-r08-r07`)

## Execution Checklist
1. **Verify Prerequisites**:
   - Confirm `store_expanded` is missing from `available_outputs`
   - Ensure `account_index` and `dictionary_attached` are in `starting_stock`
   - Check remaining calls (≥3) and work units (≥3)

2. **Expand Store Group**:
   - Execute `expand_store` to produce `store_expanded`
   - Verify `store_expanded` appears in `available_outputs`

3. **Map Reporting Lines**:
   - Apply `map_lines` to generate `mapped_rows`
   - Confirm `mapped_rows` is available in `available_outputs`

4. **Aggregate Totals**:
   - Use `aggregate` to create `store_totals` from `mapped_rows`
   - Ensure aggregation grouping keys (period, store) are defined

5. **Publish Output**:
   - Call `publish` when `store_totals` is available
   - Verify worksheet meets target format: one signed total per period/store/reporting line

## Cautions
- **Outermost Group Check**: Expanding non-outermost groups voids the candidate - confirm `store` is outermost
- **Resource Limits**: 5 work units available - aggregation (2) + publish (1) = 3 units used, leaving 2 for contingencies
- **Prerequisite Order**: Dictionary must be attached before expansion, and `account_index` must exist for mapping
- **Irreversible Failures**: Any failed expansion or aggregation voids the candidate - verify success at each step

Current observations and environment feedback always override this skill.