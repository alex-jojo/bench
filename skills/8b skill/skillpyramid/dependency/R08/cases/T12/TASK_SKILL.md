# Year-End Adjustment Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` for year-end adjustments by mapping reporting lines to original postings using the attached dictionary and available indexes, while preserving the batch's separate entries.

## Possible Strategies
1. Confirm `dictionary_attached` is available (from starting_stock)
2. Expand required groups (store) if not already expanded
3. Execute `map_lines` operation using `account_index` and `dictionary_attached`
4. Validate `mapped_rows` meets delivery requirements

## Retrieved Lessons
- **dependency-r08-r05**: Load dictionary and expand groups before mapping
- **dependency-r08-r11**: Account expansion requires indexing and dictionary attachment
- **dependency-r08-r06**: Group expansion unlocks keys needed for mapping

## Execution Checklist
- **Check dictionary attachment**: Confirm `dictionary_attached` is in `available_outputs`  
- **Expand store group**: Use `expand_store` to materialize `store_expanded` (required for mapping)  
- **Map lines**: Execute `map_lines` with `account_index` and `dictionary_attached`  
- **Publish**: Submit `mapped_rows` when all prerequisites are satisfied  

## Cautions
- Ensure `account_index` and `dictionary_attached` are available before mapping  
- Verify `store_expanded` is materialized if required by the mapping process  
- Monitor work units: Mapping consumes 1 work unit, leaving 2 for potential retries  
- Do not reuse group expansions (e.g., `expand_store`) after initial application  

Current observations and environment feedback always override this skill.