---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If required_output is store_expanded: apply expand_store before publication (validated in R09/R01/R08)
- If required_output is period_expanded: apply expand_period before publication (validated in R09/R02)
- If required_output is account_expanded: apply expand_account before publication (validated in R09/R03/R08)
- If required_output is dictionary_attached: apply load_dictionary before publication (validated in R09/R04/R05)
- If required_output is mapped_rows: apply map_lines after load_dictionary, index_accounts, and expand_account (validated in R09/R05/R06)
- If required_output is store_totals: apply aggregate after mapped_rows (validated in R09/R07/R08)
- If required_output is account_index: apply index_accounts after expand_account (validated in R09/R09)
- Publication requires dictionary_attached and source_rows with period/store/account/amount fields (validated in R09/R19/R20)
- Reapplying operations with existing outputs voids the candidate (validated in R09/R14/R17)
- Partial expansions (e.g., expand_period without period_expanded) void the candidate (validated in R09/R11/R18)

## Key Observations
- R09/R01: store_expanded directly satisfies publication without other expansions
- R09/R04: dictionary_attached alone satisfies publication when no mapping is needed
- R09/R07: aggregate requires mapped_rows for store_totals
- R09/R13: account_expanded depends on dictionary_attached
- R09/R15: map_lines requires dictionary_attached, account_index, and source_rows
- R09/R16: aggregate failure indicates invalid grouping keys
- R09/R18: account_expanded is required for publication even with store/period expansions
- R09/R20: source_rows must have period/store/account/amount fields for publication

## Conflicts Resolved
- expand_period must produce period_expanded (R09/R11/R18)
- load_dictionary is required for all mapping/aggregation steps (R09/R12/R15/R16)
- index_accounts cannot be reapplied when account_index is already present (R09/R14)
- map_lines requires all three prerequisites: dictionary_attached, account_index, and source_rows (R09/R15/R16)