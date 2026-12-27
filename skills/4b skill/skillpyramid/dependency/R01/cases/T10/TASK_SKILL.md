# Ledger Close Hierarchical Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform hierarchical data expansion, dictionary mapping, and aggregation to generate `store_totals` for publication, ensuring minimal calls and resource efficiency.

## Possible Strategies
1. **Expand hierarchical groups**: Apply `expand_period` and `expand_store` to materialize period and store groups.  
2. **Map reporting lines**: Use `map_lines` to assign reporting lines, leveraging the pre-loaded `dictionary_attached`.  
3. **Aggregate totals**: Apply `aggregate` to produce `store_totals` for deliverable validation.  
4. **Publish**: Submit the worksheet once all prerequisites are met.  

## Retrieved Lessons
- **Hierarchical grouping**: Expand period, store, and account groups in sequence to ensure dependency chains.  
- **Dictionary mapping**: `map_lines` requires `dictionary_attached` and `account_expanded` (generated via `expand_account`).  
- **Aggregation**: Use `aggregate` to finalize totals for publication.  

## Execution Checklist
1. **Expand period group**: Use `expand_period` to open the period group (required for grouping logic).  
2. **Expand store group**: Use `expand_store` to open the store group (required for grouping logic).  
3. **Expand account group**: Use `expand_account` to open the account group (required for mapping lines).  
4. **Map reporting lines**: Apply `map_lines` to assign reporting lines using the pre-loaded `dictionary_attached`.  
5. **Aggregate totals**: Use `aggregate` to generate `store_totals` for deliverable validation.  
6. **Publish**: Submit the worksheet via `publish` once all required outputs (`store_totals`, `account_expanded`, `mapped_rows`) are materialized.  

## Cautions
- **Avoid reapplication**: Do not reuse already applied operations (e.g., `index_accounts`, `aggregate`) as it voids the candidate.  
- **Dictionary dependency**: Ensure `dictionary_attached` is present before using `map_lines`.  
- **Order constraints**: Expand period → store → account in sequence to maintain dependency chains.  
- **Resource limits**: Use only 5 work units and 1 release candidate to minimize calls.  

Current observations and environment feedback always override this skill.