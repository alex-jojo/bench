# Ledger Close: Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals across periods and reporting lines by sequentially expanding required groups, mapping source data, and aggregating results while respecting resource constraints.

## Possible Strategies
1. **Load Dictionary First**: Attach the account dictionary (`load_dictionary`) to enable mapping (as confirmed by dependency-r12-r07)
2. **Period Expansion**: Expand period group (`expand_period`) to unlock period-level data (per dependency-r12-r03 and dependency-r12-r09)
3. **Mapping Process**: Use `map_lines` with `account_index` to assign reporting lines to postings (as demonstrated in dependency-r12-r05)
4. **Aggregation**: Apply `aggregate` to produce final `store_totals` output (validated by dependency-r12-r07)

## Retrieved Lessons
- **Mandatory Sequence**: `load_dictionary → map_lines → aggregate` is required for store_totals (dependency-r12-r07)
- **Period Expansion Precedence**: `expand_period` must occur before mapping to enable proper grouping (dependency-r12-r03)
- **Prerequisite Enforcement**: Missing any step (e.g., skipping `load_dictionary`) causes irreversible failure (dependency-r12-r05)

## Execution Checklist
1. **Confirm Base Worksheet**: Verify `base_worksheet` is available in `initially_missing_outputs`  
2. **Expand Period Group**: Apply `expand_period` to produce `period_expanded`  
3. **Load Dictionary**: Use `load_dictionary` to generate `dictionary_attached`  
4. **Map Lines**: Execute `map_lines` with `account_index` to create `mapped_rows`  
5. **Generate Account Index**: Apply `index_accounts` to produce `account_index`  
6. **Aggregate Totals**: Run `aggregate` to generate `store_totals`  
7. **Publish Output**: Use `publish` when `store_totals` is in available_outputs  

## Cautions
- **Resource Limits**: 7 work units remain - avoid unnecessary operations  
- **Prerequisite Lock**: Missing any output (e.g., `dictionary_attached`) voids all processing  
- **Order Sensitivity**: `expand_period` must precede mapping; `aggregate` requires `mapped_rows`  
- **Single-Use Tools**: Each tool can only be applied once per order  

Current observations and environment feedback always override this skill.