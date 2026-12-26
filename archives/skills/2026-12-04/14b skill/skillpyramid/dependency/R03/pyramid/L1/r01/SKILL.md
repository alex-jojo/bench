---
name: dependency-r03-r01
description: |
  Provisional Skill: Expand Store Group for Store Key Materialization with Account Index Reuse
---

### Provisional Skill: Expand Store Group for Store Key Materialization with Account Index Reuse

**Supported Rule:**  
If the required output is `store_expanded` (as in this task's target "Hand off the worksheet with the store key materialized on its records"), then **`expand_store`** is the necessary operation to produce this output. The trajectory confirms this:  
- **Observation R01-step2** shows `expand_store` successfully generated `store_expanded` in one call, meeting the deliverable.  
- **Publication in R01-step4** was accepted after `store_expanded` was available, confirming it satisfies the task.  

**Applicability:**  
This rule applies when the worksheet lacks `store_expanded` and no prior processing has voided the candidate. The task's `starting_stock` includes only `base_worksheet`, and `expand_store` is the first operation needed to unlock the store group.  

**Unresolved Cases:**  
- **Untested Possibility:** Could other operations (e.g., `expand_account` or `map_lines`) indirectly enable `store_expanded`? Not in this case, as the trajectory shows `expand_store` alone sufficed.  
- **Evidence-Ruled-Out Cases:** Operations like `aggregate` (which produces `store_totals`) or `map_lines` (which requires `source_rows`) were unnecessary here. The trajectory’s success depended solely on `expand_store`, and attempting other operations would have wasted calls or voided the candidate.  

**Alternative Explanations Preserved:**  
- If the worksheet had dependencies on `account_expanded` or `dictionary_attached`, this rule might not apply. However, the task’s `required_output` explicitly called for `store_expanded`, and the trajectory confirmed this path was valid.  

## Workflow
1. [reuse skill: index-accounts | when: account index needed | provides: account_index]
2. Apply the `expand_store` tool to the worksheet.
3. Confirm `store_expanded` appears in `available_outputs`.

## Inputs / Expected Context
- Base worksheet with exposed account groups
- `dictionary_attached` already present (from prior `load_dictionary`)
- `account_index` generated via `index_accounts` (if required for downstream operations)

## Verification
Check that `store_expanded` is explicitly listed in `available_outputs` after execution.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet.
- Cannot be used if `dictionary_attached` is missing (would void the candidate).
- `account_index` is a prerequisite for mapping or aggregation workflows but not directly required here.
