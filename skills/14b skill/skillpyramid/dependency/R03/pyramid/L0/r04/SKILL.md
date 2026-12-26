---
name: dependency-r03-r04
description: |
  Provisional Skill: Index Accounts for Account Index Delivery
---

### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required output is `account_index` and the starting stock includes `dictionary_attached`, the `index_accounts` tool is sufficient to complete the work order. This is evidenced by trajectory **R04**, where `index_accounts` was applied directly after inspection, producing the required `account_index` and enabling successful publication.

**Applicability**:  
This rule applies to work orders targeting the delivery of an account index, provided the workbook already includes the supplier's dictionary (`dictionary_attached`). No prior expansions (e.g., `expand_account`, `expand_store`) or mappings (`map_lines`) were required in this case.

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `index_accounts` depends on unmentioned prerequisites (e.g., pre-processing of `source_rows` or `account_expanded`). The trajectory did not test scenarios where `dictionary_attached` was missing or where additional expansions were required.  
- **Ruled Out by Evidence**: The need for `map_lines` or `aggregate` in this specific case is ruled out, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable.  

**Caveat**:  
A single example cannot establish an "always" rule. While `index_accounts` succeeded here, other configurations (e.g., missing `dictionary_attached`, nested group expansions) may require additional steps. Alternative explanations (e.g., `index_accounts` relying on implicit data in `base_worksheet`) remain plausible but untested.
