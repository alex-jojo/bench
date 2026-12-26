---
name: dependency-w05-r20
description: |
  Provisional Skill: **Package Unit Required for Delivery**
---

### Provisional Skill: **Package Unit Required for Delivery**

**Observed Conditions:**  
- The work order included steps to treat_core, form_core, assemble_unit, calibrate_bench, and tune_unit.  
- Despite completing these steps, the `deliver` action was rejected, indicating incomplete acceptance criteria.  
- The `package_unit` tool was never invoked, and its output (`output:package_unit`) was absent from available_outputs at submission.  

**Established Rules:**  
- Delivery requires all outputs in the product’s acceptance rule. The absence of `output:package_unit` likely violates this rule, as it was not produced or referenced in the trajectory.  
- Reusing existing outputs (e.g., `output:shape_joint`, `output:activate_joint`) is allowed but insufficient for delivery.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The delivery acceptance rule does **not** permit skipping `package_unit` (as its absence directly caused the rejection).  
- **Untested:** Whether other unexecuted tools (e.g., `finish_work_order` with a local target) or alternative sequencing could bypass the need for `package_unit`.  

**Alternative Explanations Preserved:**  
- The acceptance rule might require additional untested outputs beyond `package_unit`.  
- The `deliver` tool might have been misapplied if the target was a local order (e.g., `finish_work_order`), but this remains unverified.  

**Actionable Insight:**  
To meet delivery requirements, ensure `package_unit` is executed before submission. Prioritize completing all outputs explicitly named in the product’s acceptance rule.
