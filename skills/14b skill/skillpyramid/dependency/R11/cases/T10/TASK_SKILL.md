# Ledger Close Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet-aggregation output (store_totals) containing one signed total per period/store/reporting line combination

## Possible Strategies
Follow the proven workflow: Expand store/period groups to access source data → Map postings to reporting lines → Aggregate by period/store/reporting line → Publish when output is complete

## Retrieved Lessons
- **dependency-r11-r20** confirms expanding store and period groups is required to unlock source_rows, a prerequisite for mapping
- **dependency-r11-r07** validates the critical sequence: index_accounts (already in starting_stock) → map_lines → aggregate → publish
- **dependency-r11-r06** establishes that dictionary_attached and account_index (both in starting_stock) are prerequisites for successful mapping

## Execution Checklist
1. Expand store group (expand_store) to unlock store_expanded
2. Expand period group (expand_period) to unlock period_expanded and source_rows
3. Map lines to reporting categories using map_lines (requires source_rows from step 2)
4. Aggregate by period/store/reporting line using aggregate (requires mapped_rows from step 3)
5. Verify store_totals output matches required format (one signed total per combination)
6. Publish when output is complete (publish)

## Cautions
- Do not reindex accounts (account_index already in starting_stock)
- Expand groups in order: store first, then period (expanding period may depend on store structure)
- Verify work unit budget before aggregation (requires 1 work unit)
- Confirm source_rows are available before mapping (expanding period is prerequisite)
- Publication will fail if store_totals doesn't exactly match deliverable requirements

Current observations and environment feedback always override this skill.