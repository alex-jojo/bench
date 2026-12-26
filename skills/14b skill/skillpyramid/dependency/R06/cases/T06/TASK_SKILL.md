# Worksheet Aggregation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) by processing hierarchical worksheet data with reporting line granularity, adhering to resource constraints.

## Possible Strategies
1. Expand period and store groups to expose source data
2. Map transactions to reporting lines using indexed accounts
3. Aggregate results by period, store, and reporting line
4. Verify resource constraints and publish final output

## Retrieved Lessons
- **hierarchical-worksheet-processing** provides structural workflow for worksheet operations
- **structured-hierarchical-data-processing** defines expansion/mapping/aggregation sequence
- **dependency-r06-r05** connects account indexing to reporting-line mapping
- **dependency-r06-r08** establishes group expansion prerequisites
- **dependency-r06-r10** validates mapping dependencies

## Execution Checklist
1. **Verify account_index availability**  
   - If missing, execute `index_accounts` using `account_expanded` from starting_stock  
   - Consumes 1 work unit and 1 call

2. **Expand store group**  
   - Apply `expand_store` to expose `source_rows` (required for mapping)  
   - Consumes 1 work unit and 1 call

3. **Expand period group**  
   - Apply `expand_period` to unlock period-specific data (required for grouping in aggregation)  
   - Consumes 1 work unit and 1 call

4. **Map postings to reporting lines**  
   - Execute `map_lines` using `source_rows` and `account_index`  
   - Produces `mapped_rows` (prerequisite for aggregation)  
   - Consumes 1 work unit and 1 call

5. **Aggregate by period/store/reporting line**  
   - Apply `aggregate` with grouping keys: period, store, reporting line  
   - Produces required `store_totals` output  
   - Consumes 1 work unit and 1 call

6. **Publish final output**  
   - Confirm `store_totals` is available in `available_outputs`  
   - Execute `publish` to submit worksheet  
   - Consumes 1 call (no work unit cost)

## Cautions
- Avoid reusing operations already performed by the supplier (single-use constraint)
- Verify prerequisite outputs before applying processing steps (e.g., `account_index` before `map_lines`)
- Monitor work unit consumption (6 available) to prevent premature exhaustion
- Ensure expansion operations follow hierarchical nesting rules (e.g., `expand_store` before `map_lines`)
- If `source_rows` are not exposed after expansions, consider alternative expansion sequences

Current observations and environment feedback always override this skill.