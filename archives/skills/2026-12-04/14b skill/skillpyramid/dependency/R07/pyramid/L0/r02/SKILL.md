---
name: dependency-r07-r02
description: |
  Provisional Skill for Account Handoff Tasks
---

### Provisional Skill for Account Handoff Tasks

**Supported Rule:**  
When the required output is `account_expanded`, **use `expand_account`** to materialize source account codes. This action is necessary to fulfill the target of the work order. The trajectory confirms that completing `expand_account` (step 3) directly contributed to the accepted publication (step 4).

**Applicability:**  
- This rule applies to tasks where the deliverable explicitly requires `account_expanded` and the worksheet lacks it initially.  
- The example demonstrates that `expand_account` must be performed **before publication**, as it generates the required output.  

**Unresolved Cases:**  
- **Untested Possibility:** Other expansions (e.g., `expand_period`) may be performed independently but are not strictly required for the target. The trajectory includes `expand_period` (step 2), but its necessity for the deliverable is unconfirmed.  
- **Evidence Rules Out:** Using `expand_account` is mandatory for this task. The trajectory shows that skipping it would fail to meet the deliverable, as `account_expanded` is explicitly required.  

**Observations from Trajectory R02:**  
- `expand_account` (step 3) produced `account_expanded`, which was validated by the publication (step 4).  
- `expand_period` (step 2) did not contribute to the required output but was executed without penalty.  
- Inspection (step 1) revealed initial available outputs, enabling informed tool selection.  

**Alternative Explanations Preserved:**  
- The order of expansions (e.g., `expand_period` before `expand_account`) may be reordered without affecting success, as independent operations are allowed.  
- The `inspect` step is optional but useful for verifying prerequisites.  

**Key Constraint:**  
A single example (R02) cannot establish universal rules. For instance, `expand_period` might be required in other scenarios, but this case does not confirm that. Always verify dependencies against the work order’s specific requirements.
