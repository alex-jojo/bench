---
name: sequential-group-expansion-mapping
description: |
  Abstract schema for hierarchical data processing through group expansion, indexing, mapping, and aggregation.
---

# Sequential Group Expansion and Mapping for Data Processing

## Purpose
Define a standardized workflow for hierarchical data processing involving store, period, and account group expansions, followed by indexing, mapping, and aggregation to generate required outputs.

## When to Use
Work orders requiring hierarchical data transformation with group expansions and subsequent transformations (e.g., indexing, mapping, aggregation) to produce structured outputs like store_expanded, period_expanded, account_expanded, mapped_rows, and store_totals.

## Inputs / Expected Context
- Initial worksheet with supplier's batch data
- Pre-loaded dictionary (dictionary_attached) for account indexing
- Exposed store, period, and account groups for expansion
- Available tools: expand_store, expand_period, expand_account, index_accounts, map_lines, aggregate, publish

## Workflow
1. **Group Expansion**: Sequentially expand store, period, and account groups to materialize grouping keys (store_expanded, period_expanded, account_expanded).
2. **Indexing**: Build account index (account_index) using dictionary_attached and expanded account data.
3. **Mapping**: Assign reporting lines to source postings via map_lines, generating mapped_rows.
4. **Aggregation**: Combine mapped data with grouping keys to produce totals (store_totals).
5. **Publication**: Submit worksheet for delivery once required outputs (e.g., store_expanded, mapped_rows, store_totals) are present.

## Verification
- Confirm presence of required outputs (store_expanded, period_expanded, account_expanded, mapped_rows, store_totals) in available_outputs.
- Validate successful publication with task_success: true.
- Ensure no irreversible failures (e.g., candidate_void) during tool application.

## Constraints / Guardrails
- Group expansions must follow strict order (store → period → account) for proper context.
- Indexing requires dictionary_attached and expanded account data.
- Mapping depends on prior indexing and expanded account/period data.
- Aggregation needs mapped_rows and grouping keys.
- Publication is only valid when all deliverable outputs are explicitly present.

## Output
Standardized schema for hierarchical data processing, enabling reuse of group expansion and transformation workflows across similar tasks.
