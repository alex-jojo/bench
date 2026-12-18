---
name: dependency-w03-r05
description: |
  Skill: Sequential Core and Joint Preparation for Product-Luma Assembly
---

### Skill: Sequential Core and Joint Preparation for Product-Luma Assembly  
**Supported Rules**:  
- **Core Treatment and Formation**: `treat_core` → `form_core` must precede joint and assembly steps.  
- **Joint Activation and Shaping**: `activate_joint` → `shape_joint` are prerequisites for `assemble_unit`.  
- **Assembly Dependency**: `assemble_unit` requires all core and joint outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`).  
- **Submission**: Use `finish_work_order` after completing all required outputs.  

**Observations**:  
- The trajectory successfully completes the product-luma by executing `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, and `finish_work_order` in sequence.  
- Each step’s output is reused as input for subsequent operations, confirming dependency chains.  
- The final submission via `finish_work_order` accepts the product, validating the sequence.  

**Unresolved Cases**:  
- **Alternative Order**: Could `form_core` precede `treat_core`? The evidence does not rule this out, as the trajectory only tests one valid sequence.  
- **Inspection Role**: The `inspect` tool was unused here; its necessity for other configurations remains undetermined.  
- **Core Treatment Variability**: If `treat_core` were omitted, would `form_core` suffice? The trajectory’s success depends on both steps, but this is not tested.  

**Applicability**:  
This skill applies to product-luma orders requiring core and joint processing. It assumes the fixed acceptance rule of `assemble_unit` as the final step. Other deliverables may require different sequences.
