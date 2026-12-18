---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **If target is store_expanded/account_expanded/period_expanded**: Expand the corresponding group directly (expand_store, expand_account, or expand_period) to fulfill the deliverable. These operations produce the required output without needing intermediate steps or other tools. (Supported by R03/R01, R03/R02, R03/R03)
- **If target is mapped_rows**: Execute load_dictionary → index_accounts → map_lines → publish. Expansions (expand_account/period/store) may be omitted if starting_stock contains expanded groups (R03/R06). Requires dictionary_attached for index_accounts and account_index for map_lines. (Supported by R03/R06, R03/R04, R03/R05)
- **If target is store_totals**: Execute index_accounts → map_lines → aggregate. Requires mapped_rows as input for aggregation. (Supported by R03/R07)
- **Mandatory prerequisites**: 
  - expand_account must follow store_expanded/period_expanded (R03/R11)
  - index_accounts requires dictionary_attached (R03/R12)
  - map_lines requires account_index (R03/R16)
  - aggregate requires mapped_rows (R03/R17)
  - publication requires period_expanded (R03/R18)
- **Starting stock checks**: If expanded groups (store_expanded, account_expanded, period_expanded) are present in starting_stock, skip expansions. If account_index is missing, call index_accounts. If dictionary_attached is present, skip load_dictionary.
- **Terminal acceptance**: Publication succeeds only if all required outputs (target + mandatory dependencies) are available. Rejected if any prerequisite is missing (e.g., period_expanded for publication, account_index for map_lines).

## Key observations
- R03/R01: expand_store generates store_expanded directly.
- R03/R06: load_dictionary → index_accounts → map_lines produces mapped_rows.
- R03/R18: publication fails without period_expanded.
- R03/R16: map_lines fails without account_index.
- R03/R12: index_accounts fails without dictionary_attached.
- R03/R17: aggregate fails without mapped_rows.

