---
name: dependency-w07-r04
description: |
  Provisional Skill: Direct Shaping of Joint When Activated Joint is Available
---

### Provisional Skill: Direct Shaping of Joint When Activated Joint is Available  
**Supported Rules**:  
- If the **activated joint** (output:activate_joint) is present in starting_stock, the **shape_joint** tool can be applied directly to produce the required **shaped joint** (output:shape_joint) without intermediate steps like calibration, core-forming, or treatment.  
- The **finish_work_order** tool can be used immediately after shaping to submit the deliverable, as the target output is achieved in a single processing step.  

**Observations**:  
- The trajectory confirms that **shape_joint** was executed successfully when **output:activate_joint** was already available, producing the required **output:shape_joint**.  
- No other tools (e.g., calibrate_bench, form_core) were used, indicating they are not required for this specific task in this context.  

**Unresolved Cases**:  
- **Untested Possibility**: Other workflows might require additional steps (e.g., calibration or core treatment) if the target deliverable depends on multiple components.  
- **Evidence Rules Out**: In this instance, the **shaped joint** was achieved independently of core-related processes or tuning, suggesting such steps are irrelevant to this particular task.  

**Note**: This skill applies to scenarios where the activated joint is pre-present. Other configurations may necessitate different dependencies.
