---
name: dependency-w06-r02
description: |
  Provisional Skill: Form Core with Joint Shaping and Calibration
---

### Provisional Skill: Form Core with Joint Shaping and Calibration  
**Supported Rules**:  
- If the **treated_core** output is present in starting_stock, the **form_core** tool can be applied directly to produce the required **form_core** output without intermediate steps.  
- The **finish_work_order** tool should be used immediately after generating **form_core** to submit the deliverable, as it aligns with the target "Produce the formed core output."  

**Observations**:  
- The trajectory confirms that **treated_core** was already in starting_stock, and **form_core** was successfully generated via the **form_core** tool.  
- Inspection after processing verified both **treated_core** and **form_core** as available outputs, satisfying the target requirement.  

**Unresolved Cases**:  
- This case does not rule out scenarios where **form_core** might require additional steps (e.g., calibration or assembly) if **treated_core** is absent or if other constraints apply.  
- The use of **finish_work_order** assumes the target is a *local order*; alternative submission tools (e.g., **deliver**) may be required for *product orders* with stricter acceptance rules.  

**Alternative Explanations**:  
- The presence of **treated_core** might not always guarantee **form_core** can be produced directly, depending on hidden dependencies or resource constraints.  
- The efficiency gap (actual calls = 4 vs. minimum = 2) suggests potential for optimizing step ordering or reusing outputs in other workflows.

[reuse skill: reuse-shape-joint | when: activate_joint is available | provides: shaped joint for core formation]

## Workflow
1. [reuse skill: reuse-shape-joint | when: activate_joint is available | provides: shaped joint for core formation]
2. If **treated_core** is present in starting_stock, execute the **form_core** tool to produce **form_core** output.
3. Immediately use **finish_work_order** to submit the deliverable after generating **form_core**.

## Verification
- Confirm **shape_joint** is available in `available_outputs` after step 1.
- Verify **form_core** is present in `available_outputs` after step 2.
- Ensure **finish_work_order** completes without errors.

## Constraints / Guardrails
- Requires **activate_joint** to be available for joint shaping.
- **form_core** tool is single-use; repeating it after success will scrap the workpiece.
- Assumes **treated_core** is present in starting_stock for direct processing.
