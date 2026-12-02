---
name: dependency-w08-r07
description: |
  Provisional Skill: Product Nova Assembly Workflow with Core Treatment
---

### Provisional Skill: Product Nova Assembly Workflow with Core Treatment  
**Purpose**  
Assemble the product nova by executing core treatment, joint shaping, unit assembly, and calibration in any order while ensuring all required outputs are produced.

**When to Use**  
Valid when the work order requires `product-nova` and the starting stock may lack `treat_core`, requiring its explicit production.

**Inputs / Expected Context**  
- Starting stock may contain `activate_joint`, `form_core` (optional).  
- `treat_core` may be missing and requires explicit production.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r04 | when: shape_joint required | provides: shape_joint]  
3. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
4. [reuse skill: calibrate_bench | when: calibrate_bench required | provides: calibrate_bench]  
5. [reuse skill: tune_unit | when: tune_unit required | provides: tune_unit]  
6. Inspect available_outputs to confirm all required outputs are present.  
7. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:treat_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, and `output:tune_unit` are in `available_outputs`.  
- Ensure no missing_processing_prerequisite errors occur.  

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for `treat_core`.  
- Reusing `dependency-w08-r04` and `dependency-w08-r05` preserves their original constraints.  
- Repeating any operation when already present causes `candidate_void` failure.  

**Output**  
- Complete `product-nova` with all required outputs produced and validated.
