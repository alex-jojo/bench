---
name: dependency-r10-r08
description: |
  Provisional Skill: Account Expansion Enables Source Rows (With Prerequisite Validation)
---

### Provisional Skill: Account Expansion Enables Source Rows (With Prerequisite Validation)

**Observations from Trajectory R08:**  
- Expanding the account group (`expand_account`) generates the `source_rows` required for the deliverable.  
- `source_rows` becomes available in `available_outputs` *after* `expand_account` is executed, enabling successful publication.  
- Expanding store (`expand_store`) and period (`expand_period`) alone do not produce `source_rows`, but are prerequisites for account expansion (indirectly).  

**Supported Rule:**  
To fulfill a deliverable requiring `source_rows`, expanding the account group is necessary. This step unlocks the original postings needed for the worksheet.  

**Applicability:**  
- When the required output is `source_rows` and it is missing from the starting stock, use `expand_account` to generate it.  
- Avoid redundant expansions (e.g., `expand_store` or `expand_period` without account expansion) unless the deliverable explicitly requires those groupings.  

**Unresolved Cases:**  
- Whether `source_rows` could be generated via alternative paths (e.g., mapping or aggregation) remains untested.  
- The necessity of expanding store/period first is unconfirmed; this trajectory succeeded without testing their independence.  

**Evidence Rules Out:**  
- Expanding store or period alone suffices to produce `source_rows` (noted in `available_outputs` after `expand_account`, not earlier).  

**Alternative Explanations Preserved:**  
- Other sequences (e.g., `expand_account` first) might also work, but this trajectory confirms account expansion is critical.

## Workflow
1. [reuse skill: inspect-and-validate-prerequisites | when: before executing expand_account | provides: ensures worksheet state and dependencies are valid]
2. Execute `expand_account` to generate `source_rows` if it is missing from the starting stock.  
3. Confirm `source_rows` is now available in `available_outputs` before proceeding.  
4. Avoid executing `expand_store` or `expand_period` unless the deliverable explicitly requires those groupings.  

## Verification
- Confirm `source_rows` is generated via `expand_account` and validated through the reuse reference.  
- Ensure no redundant expansions are executed without prerequisite validation.  

## Constraints / Guardrails
- The reuse reference ensures operations are skipped if dependencies (e.g., `source_rows`) are unmet.  
- Redundant expansions (e.g., `expand_store` without `expand_account`) are explicitly avoided.
