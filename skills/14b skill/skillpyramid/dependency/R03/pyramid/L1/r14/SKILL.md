---
name: dependency-r03-r14
description: |
  Provisional Skill: Dictionary Attachment and Expansion Order
---

### Provisional Skill: Dictionary Attachment and Expansion Order

**Supported Rule:**  
If the worksheet already includes `dictionary_attached` in `starting_stock`, invoking `load_dictionary` is redundant and voids the candidate. This is confirmed by trajectory R14, where calling `load_dictionary` after `dictionary_attached` was present in the initial state caused irreversible failure (observation: `"candidate_voided": true`).

**Applicability:**  
- **Untested Possibility:** The order of expansions (e.g., `expand_account` or `expand_period` before `expand_store`) might be necessary to unlock `source_rows`, but this remains untested in R14.  
- **Evidence-Ruled-Out Case:** Reusing `load_dictionary` when `dictionary_attached` is already present is invalid and terminates the order.  

**Unresolved Cases:**  
- Whether `expand_account` or `expand_period` are prerequisites for generating `source_rows` (trajectory R14 did not attempt these steps).  
- Whether `map_lines` or `aggregate` could complete the deliverable without full expansion (trajectory R14 failed before testing these).  

**Alternative Explanations:**  
The failure in R14 might have been avoided by skipping `load_dictionary` and proceeding to expand account/period groups, but this remains speculative.

## Workflow
1. [reuse skill: index-accounts | when: account index needed | provides: account_index]
2. Apply the `load_dictionary` tool to the worksheet (if `dictionary_attached` is not already present).
3. Confirm `dictionary_attached` appears in `available_outputs`.
4. Proceed with expansion steps (e.g., `expand_account`, `expand_period`, or `expand_store`) as needed to unlock `source_rows`.
5. Verify that `source_rows` and `account_index` are explicitly listed in `available_outputs` after execution.

## Verification
Check that `account_index` and `source_rows` are explicitly listed in `available_outputs` after execution.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet.
- Cannot be used if `dictionary_attached` is missing (would void the candidate).
- Cannot reuse `load_dictionary` when `dictionary_attached` is already present.
- Does not handle prerequisite expansions or dictionary attachment directly.
