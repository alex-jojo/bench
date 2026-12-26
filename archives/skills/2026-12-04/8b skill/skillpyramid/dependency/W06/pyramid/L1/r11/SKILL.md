---
name: dependency-w06-r11
description: |
  Skill: Prerequisite for Formed Core Output with Joint Shaping
---

### Skill: Prerequisite for Formed Core Output with Joint Shaping  
**Supported Rule**: To produce `output:form_core`, the `treat_core` operation must be completed prior to attempting `form_core`. This rule is reinforced by the necessity of `output:shape_joint` as a prerequisite, which is explicitly required by the workflow.  

**Applicability**: This rule applies when the `form_core` tool fails due to a "missing_processing_prerequisite" error, as observed in the trajectory. The failure of `form_core` (step 4) occurred despite the presence of `output:activate_joint`, `output:shape_joint`, and `output:calibrate_bench`, which were available after steps 1–3. This rules out the possibility that these outputs alone suffice for `form_core`.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `treat_core` is universally required for `form_core` or if other untested dependencies (e.g., `assemble_unit`, `tune_unit`) might also be necessary.  
- The failure could also stem from unobserved resource constraints (e.g., insufficient work units) or an untested order of operations.  

**Observations**:  
- The `form_core` step failed with a "missing_processing_prerequisite" error, indicating an unmet requirement.  
- The available outputs at step 3 included `output:activate_joint`, `output:shape_joint`, and `output:calibrate_bench`, but not `output:treat_core`.  
- This evidence supports the hypothesis that `treat_core` is a prerequisite for `form_core`, though it does not definitively prove it (as other untested factors could also explain the failure).  

**Alternative Explanations**:  
- The failure might be due to an unobserved dependency (e.g., `assemble_unit` or `tune_unit`).  
- The error could result from a resource constraint (e.g., insufficient work units) rather than an unmet prerequisite.  

### Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
2. Execute the `form_core` tool to generate `output:form_core` after confirming `output:treat_core` is available.

### Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock and `output:treat_core` to be available for `form_core`.
