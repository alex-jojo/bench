---
name: dependency-w04-r02
description: |
  Provisional Skill: Formed Core Production via Treated Core Input
---

### Provisional Skill: Formed Core Production via Treated Core Input  
**Supported Rules**:  
- If the **treated core** output is available in starting_stock, the **form_core** tool can be applied directly to produce the **formed core** output.  
- The **finish_work_order** tool is valid for submission when the **formed core** is the sole required output.  

**Observations**:  
- The trajectory confirms that the **treated core** (starting_stock) enables **form_core** to generate the target **formed core** without intermediate steps.  
- Inspection after **form_core** verifies the output is available, and **finish_work_order** successfully submits the deliverable.  

**Unresolved Cases**:  
- This example does not address scenarios where additional prerequisites (e.g., calibration, assembly) might be required for **form_core**.  
- Alternative paths (e.g., using **shape_joint** or **tune_unit**) are not ruled out but are irrelevant to this specific target.  

**Applicability**:  
Valid for work orders requiring **output:form_core** with **output:treat_core** pre-existing in starting_stock. Does not generalize to all cases.
