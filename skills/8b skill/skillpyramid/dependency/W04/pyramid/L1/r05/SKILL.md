---
name: dependency-w04-r05
description: |
  Provisional Skill: Core and Joint Processing Sequence for Product-Luma with Core Preparation Reuse
---

### Provisional Skill: Core and Joint Processing Sequence for Product-Luma  
**Supported Rules**:  
1. **Core Preparation**: [reuse skill: core-preparation-sequence | when: core material requires treatment and formation | provides: treated and formed core] must precede joint processing.  
   - Observed: The sequence produces `output:treat_core` and `output:form_core` before any joint operations.  
   - Acceptance rule for `product-luma` requires all outputs, including `form_core` (implied by terminal success).  

2. **Joint Activation and Shaping**: `activate_joint` → `shape_joint` must follow core steps.  
   - Observed: `activate_joint` (step 3) and `shape_joint` (step 4) are executed after core steps.  

3. **Assembly and Submission**: `assemble_unit` → `finish_work_order` completes the workflow.  
   - Observed: `assemble_unit` (step 5) is completed before final submission (step 6).  

**Applicability**:  
- Valid for product-luma targets requiring all outputs in the acceptance rule.  
- Assumes core and joint operations are prerequisites for assembly.  

**Unresolved Cases**:  
- **Alternative Order**: Could `calibrate_bench` (unexecuted in this trajectory) be a prerequisite? The evidence does not rule this out, as the trajectory skips it.  
- **Dependency Flexibility**: Could `assemble_unit` precede `treat_core`? The terminal success rules out this possibility for this instance, but other configurations might allow it.  

**Caveats**:  
- This sequence is optimal for the observed success but does not guarantee universal applicability.  
- Skipping `calibrate_bench` (or other tools) may be permissible if the acceptance rule does not require it.  

**Cited Observations**:  
- All steps completed without irreversible failure.  
- Final submission (`finish_work_order`) accepted the product-luma.  
- No workpiece scrapage, confirming dependency adherence.
