# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` for year-end adjustments by expanding required groups and mapping original postings to reporting lines while preserving separate entries with signed amounts.

## Possible Strategies
1. Expand missing groups (period and account) to create `period_expanded` and `account_expanded` using `expand-group`.
2. Use existing `account_index` and `dictionary_attached` from starting stock.
3. Apply `map_lines` to assign reporting lines to original postings.
4. Verify `mapped_rows` meets requirements before publishing.

## Retrieved Lessons
- **expand-group**: Expand groups sequentially (period → account) as outermost remaining groups are required for mapping.
- **dependency-r10-r05**: Use `map_lines` with existing `account_index` and expanded account group to produce `mapped_rows`.
- **Constraints**: Ensure expansions target outermost groups first; preserve signed amounts during mapping.

## Execution Checklist
- **Check Initial State**: Confirm `account_index` and `dictionary_attached` are present (from starting stock).  
- **Expand Period Group**: Use `expand_period` to generate `period_expanded` (call 1).  
- **Expand Account Group**: Use `expand_account` to generate `account_expanded` (call 2).  
- **Map Lines**: Apply `map_lines` to create `mapped_rows` (call 3).  
- **Verify Output**: Confirm `mapped_rows` appears in `available_outputs` and contains separate entries with signed amounts.  
- **Publish**: Submit worksheet with `mapped_rows` once validated (call 4).  

## Cautions
- **Irreversible Operations**: Expanding groups or mapping after outputs exist will void the candidate.  
- **Group Order**: Expand `period_expanded` before `account_expanded` as period is outermost.  
- **Preserve Entries**: Ensure `map_lines` retains separate entries with equal signed amounts as required.  
- **Work Unit Limits**: 3 work units are allocated (expand: 2, map: 1). No further operations allowed after publication.  

Current observations and environment feedback always override this skill.