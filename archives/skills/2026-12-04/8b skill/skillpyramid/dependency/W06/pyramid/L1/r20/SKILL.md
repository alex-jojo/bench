---
name: dependency-w06-r20
description: |
  Provisional Skill: Product Delivery Requires All Acceptance Rule Outputs with Joint Shaping Reused
---

### Provisional Skill: Product Delivery Requires All Acceptance Rule Outputs with Joint Shaping Reused  
**Supported Rules:**  
- **Delivery Acceptance Rule:** A product delivery order requires all outputs in its acceptance rule. This skill ensures all required outputs are completed before submission.  
- **Order of Operations:** Independent operations (e.g., `package_unit`) must be completed before submission.  

**Workflow:**  
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]  
2. Execute `form_core` when `treat_core` is available.  
3. Execute `assemble_unit` when `shape_joint` is available.  
4. Execute `tune_unit` when `assemble_unit` is available.  
5. Execute `package_unit` when `tune_unit` is available.  
6. Submit via `deliver` when all required outputs are in `available_outputs`.  

**Inputs / Expected Context**  
- `output:activate_joint` must be present in starting_stock.  
- `output:treat_core` must be available for `form_core`.  
- `output:calibrate_bench` must be available for `tune_unit`.  

**Verification**  
- Confirm `output:shape_joint`, `form_core`, `assemble_unit`, `tune_unit`, and `package_unit` are in `available_outputs` before submission.  

**Constraints / Guardrails**  
- All operations are single-use; repeating any step after success will scrap the workpiece.  
- `package_unit` is mandatory for delivery acceptance.  

**Output**  
- All required outputs for delivery acceptance, including `package_unit`.
