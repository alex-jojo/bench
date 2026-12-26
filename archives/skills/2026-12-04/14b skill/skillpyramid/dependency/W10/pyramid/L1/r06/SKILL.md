---
name: dependency-w10-r06
description: |
  Provisional Skill: **Product-Vela Assembly Workflow with Reused Prerequisites**
---

### Provisional Skill: **Product-Vela Assembly Workflow with Reused Prerequisites**

**Observed Conditions & Supported Rules**  
- **Starting Stock**: Activated joint, formed core, treated core outputs are pre-present.  
- **Required Steps for Success**:  
  1. [reuse skill: core-formation-and-assembly-prerequisites | when: foundational core and assembly outputs needed | provides: output:form_core, output:assemble_unit]  
  2. **Shape Joint** (`shape_joint`) → Produces `output:shape_joint`.  
  3. **Calibrate Bench** (`calibrate_bench`) → Produces `output:calibrate_bench`.  
  4. **Submit via `finish_work_order`** after all required outputs are available.  

**Applicability**  
This sequence satisfies the product-vela acceptance rule for this instance, leveraging pre-existing stock and adding three new outputs. The submission tool `finish_work_order` confirms compliance with the target.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `tune_unit` or `package_unit` be optional here? (Not tested; their omission might be coincidental or rule-specific.)  
  - Could the order of operations vary (e.g., calibrate before shaping)? (Not ruled out; dependencies are not explicitly defined.)  
- **Ruled Out by Evidence**:  
  - Repeating steps (e.g., re-shaping the joint) is invalid, as it would scrap the workpiece.  
  - Submitting before completing `assemble_unit` or `calibrate_bench` is invalid (observed failure would occur, but not tested here).  

**Preserved Alternatives**  
Other workflows might exist if starting stock differs or acceptance rules require additional outputs (e.g., `treat_core` → `tune_unit`). This example does not generalize to all product-vela cases.
