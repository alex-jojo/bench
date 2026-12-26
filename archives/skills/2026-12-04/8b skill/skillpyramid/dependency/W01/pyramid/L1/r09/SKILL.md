---
name: dependency-w01-r09
description: |
  Assemble product-nova using direct processing for core formation and sequential operations
---

### Product Nova Assembly Sequence with Direct Processing Reuse  
**Purpose**  
Assemble a product-nova by executing core formation with direct processing and following sequential operations for joint preparation, unit assembly, and calibration.  

**When to Use**  
- Requires forming a core with no prerequisites  
- Needs joint activation and shaping after core formation  
- Requires unit assembly, calibration, and tuning in sequence  
- Has pre-existing `treat_core` in starting stock  

**Inputs / Expected Context**  
- Starting stock contains `treat_core`  
- No prerequisites for `form_core`  
- Dedicated tools available for all operations: `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: form_core | provides: form_core]  
2. Execute `activate_joint` to prepare joint components  
3. Run `shape_joint` after activation for precision  
4. Assemble unit with `assemble_unit`  
5. Calibrate bench using `calibrate_bench`  
6. Tune unit with `tune_unit`  
7. Submit with `finish_work_order` after collecting all required outputs  

**Verification**  
- Confirm `form_core` appears in `available_outputs` via reuse  
- Validate all six outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`) are present  
- Ensure `finish_work_order` succeeds with pre-existing `treat_core`  

**Constraints / Guardrails**  
- Relies on `direct-single-output-processing` for core formation  
- Requires strict sequence for joint operations  
- Cannot omit `calibrate_bench` or `tune_unit` without invalidating acceptance  
- Assumes `treat_core` is always in starting stock  

**Output**  
- Fully assembled product-nova meeting acceptance rule with all required outputs
