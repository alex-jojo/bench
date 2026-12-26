---
name: dependency-w07-r20
description: |
  Provisional Skill: Delivery Precondition Verification
---

### Provisional Skill: Delivery Precondition Verification

**Observed Conditions**:  
- Starting stock included `output:form_core`, `output:shape_joint`, `output:treat_core`, and `output:activate_joint`.  
- Steps executed: `assemble_unit` → `tune_unit` → `calibrate_bench` → `deliver`.  
- Delivery failed with `publication_rejected`, indicating incomplete acceptance criteria.  
- Available outputs at delivery attempt included `output:assemble_unit`, `output:tune_unit`, `output:calibrate_bench`, but not `output:package_unit`.  

**Supported Rules**:  
1. **Delivery requires all outputs in the acceptance rule** (unspecified but implied by rejection).  
2. **`package_unit` is likely a required precursor to delivery** (not executed in the trajectory).  
3. **Independent operations** (e.g., `calibrate_bench`) can be reordered but do not substitute for missing required outputs.  

**Untested Possibility**:  
- The acceptance rule might require `output:package_unit` alongside other steps, which was not tested in this trajectory.  

**Evidence-Ruled-Out Cases**:  
- Delivering without executing `package_unit` is insufficient for acceptance (per the rejection).  
- Repeating steps like `assemble_unit` would scrap the workpiece (per instructions).  

**Alternative Explanations**:  
- The acceptance rule might involve additional untested steps (e.g., `tune_unit` or `inspect`).  
- The `inspect` tool could clarify required outputs but was not used here.  

**Applicability**:  
This skill applies to work orders requiring delivery, emphasizing verification of all acceptance-rule outputs before submission.
