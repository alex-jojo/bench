# Ledger Close: Period-Store Aggregate

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-specific store totals by expanding period/store groups, mapping reporting lines, indexing accounts, and aggregating data. The deliverable is `store_totals`, which must be published after meeting the required criteria.

## Possible Strategies
1. **Expand period and store groups** to access their expanded states (`period_expanded`, `store_expanded`).  
2. **Index accounts** to build the account index required for aggregation.  
3. **Map reporting lines** to assign lines to source accounts.  
4. **Aggregate** totals by period and store using the `aggregate` tool.  
5. **Publish** the worksheet once `store_totals` is generated.  

## Retrieved Lessons
- **`tool-based-output-publication`**: Apply a tool (e.g., `aggregate`) to generate the required output (`store_totals`) and then publish.  
- **`tool-output-publish`**: Follow the pattern of tool application followed by publication.  
- **`dependency-r06-r20`**: Preserve `source_rows` if required, but this task focuses on `store_totals` and does not require it.  

## Execution Checklist
1. **Expand period group**: Use `expand_period` to generate `period_expanded`.  
2. **Expand store group**: Use `expand_store` to generate `store_expanded`.  
3. **Index accounts**: Use `index_accounts` to build the account index (`account_index`).  
4. **Map reporting lines**: Use `map_lines` to assign lines to source accounts (`mapped_rows`).  
5. **Aggregate totals**: Use `aggregate` to produce `store_totals` by grouping on period and store.  
6. **Publish**: Use `publish` to submit the worksheet for delivery once `store_totals` is present.  

## Cautions
- **Avoid reusing already applied operations**: Do not reapply `expand_period`, `expand_store`, or `index_accounts` if they’ve already been used.  
- **Ensure prerequisite expansions**: `period_expanded` and `store_expanded` must be available before aggregation.  
- **Check resource limits**: Each tool application costs 1 work unit and 1 call. Monitor remaining resources (6 work units, 8 calls).  
- **Publication dependency**: `publish` is only valid if `store_totals` is explicitly present in `available_outputs`.  

Current observations and environment feedback always override this skill.