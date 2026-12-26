# Ledger Close Processing for Year-End Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical financial aggregation to produce store_totals with one signed total per period-store-reporting line combination, preserving year-end adjustment entries

## Possible Strategies
1. Load account dictionary to enable account indexing
2. Map source rows to reporting lines using indexed accounts
3. Aggregate mapped data by period/store/reporting line
4. Verify output meets delivery requirements

## Retrieved Lessons
- From "Mapping Lines for Reporting-Line Detail": map_lines requires dictionary_attached and account_index as prerequisites
- From "Hierarchical Data Processing Workflow": sequential expansion → indexing → mapping → aggregation workflow
- From "Reporting Line Assignment Workflow": store_expanded must be available before mapping can occur

## Execution Checklist
1. Check if dictionary_attached is present (via inspect). If missing:
   - Apply load_dictionary (requires 1 work unit)
2. Apply index_accounts to create account_index (requires 1 work unit)
3. Apply map_lines to generate mapped_rows (requires 1 work unit)
   - Prerequisites: source_rows (already in starting_stock) and account_index
4. Apply aggregate to produce store_totals (requires 1 work unit)
   - Grouping keys: period, store, reporting line
5. Verify store_totals contains exactly one signed total per combination
6. Publish worksheet when deliverable is complete

## Cautions
- Do not reuse already-performed operations (check via inspect)
- Aggregation requires mapped_rows as input
- Year-end adjustment entries must remain unaggregated
- Work units limit processing steps (only 4 available)
- Single-use operations void the candidate if reapplied
- Ensure period_expanded/store_expanded are available before mapping

Current observations and environment feedback always override this skill.