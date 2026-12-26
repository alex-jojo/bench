---
name: dependency-w11-r12
description: |
  Skill: Prerequisite Dependency for Shaped Joint Output
---

### Skill: Prerequisite Dependency for Shaped Joint Output  
**Supported Rules:**  
- **shape_joint** requires **activate_joint** as a prerequisite.  
- **activate_joint** must be produced before **shape_joint** can be executed.  
- **treat_core** (starting stock) is not a direct input for **shape_joint**.  

**Applicability:**  
This rule applies to work orders targeting **output:shape_joint**. The failure in the trajectory confirms that **shape_joint** cannot be executed without **activate_joint**, which was omitted in the steps.  

**Unresolved Cases:**  
- **Untested Possibility:** Could **assemble_unit** or **form_core** indirectly influence **shape_joint**?  
- **Evidence Rules Out:** The failure explicitly ties to a missing prerequisite (**activate_joint**), not incomplete steps like **assemble_unit** or **form_core**.  

**Observations:**  
- **Step 4** failure: **shape_joint** was attempted without **activate_joint**, leading to a **missing_processing_prerequisite** error.  
- **Starting Stock:** **treat_core** was present but unrelated to the failure.  
- **Available Outputs:** After **form_core** and **assemble_unit**, **activate_joint** was missing.  

**Preserved Alternatives:**  
- If **activate_joint** is not required, the failure might stem from unobserved dependencies (e.g., **calibrate_bench**). However, the terminal cause explicitly attributes the failure to a missing prerequisite, ruling out unrelated steps.
