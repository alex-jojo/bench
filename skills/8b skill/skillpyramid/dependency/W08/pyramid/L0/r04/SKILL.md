---
name: dependency-w08-r04
description: |
  Skill: Direct Shaping from Activated Joint
---

### Skill: Direct Shaping from Activated Joint  
**Supported Rules**:  
- If the **activated joint** output is present in starting_stock, the **shape_joint** tool can be applied directly to produce the required **shaped joint** output.  
- The **finish_work_order** tool is valid for submission when the target output (**output:shape_joint**) is achieved.  

**Observations**:  
- The trajectory confirms that **shape_joint** completes successfully when **output:activate_joint** is already available, requiring no additional preprocessing (e.g., calibration or core treatment).  
- Inspection steps validate the presence of **output:shape_joint** after its production, ensuring alignment with the work order’s target.  

**Unresolved Cases**:  
- **Calibration or core treatment** steps (e.g., **calibrate_bench**, **form_core**, **treat_core**) are not ruled out for other scenarios but were unnecessary here due to the starting stock.  
- The use of **finish_work_order** instead of **deliver** suggests the target was a **local order**, not a delivery order requiring additional packaging or assembly.  

**Applicability**:  
This skill applies specifically to work orders where **output:activate_joint** is pre-existing and the target is **output:shape_joint**. It does not generalize to cases requiring intermediate steps or different submission tools.
