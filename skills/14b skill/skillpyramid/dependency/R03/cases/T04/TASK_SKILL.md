# Ledger Close Aggregation Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data aggregation with grouping requirements for financial worksheets requiring period-store-line dimensionality  

## Possible Strategies  
1. Expand store, account, and period groups sequentially to materialize source_rows  
2. Map original postings to reporting lines using account_index  
3. Aggregate by period-store-line dimensions using grouping keys  
4. Publish when store_totals meets deliverable requirements  

## Retrieved Lessons  
- Group expansion sequence (store → account → period) is critical for source_rows materialization (dependency-r03-r08)  
- Mapping lines requires account_index and period_expanded prerequisites (dependency-r03-r05)  
- Sequential tool application with prerequisite checks ensures resource efficiency (data-preparation-mapping-workflow)  

## Execution Checklist  
1. **Check available_outputs** for existing store_expanded, period_expanded, account_expanded  
2. If missing, **expand_store** → **expand_account** → **expand_period** to materialize source_rows  
3. Verify **dictionary_attached** exists; if not, **load_dictionary** first  
4. Execute **index_accounts** to create account_index  
5. Run **map_lines** to produce mapped_rows  
6. Apply **aggregate** with period-store-line grouping keys  
7. Confirm **store_totals** meets deliverable requirements  
8. Execute **publish** when worksheet is complete  

## Cautions  
- Resource-constrained environments may require prioritizing expansions that unlock multiple downstream operations  
- Aggregation requires **mapped_rows** input which depends on successful **map_lines** execution  
- Period expansion must precede line mapping in some workflows  
- Monitor work_units to avoid exhausting resources before completing aggregation  

Current observations and environment feedback always override this skill.