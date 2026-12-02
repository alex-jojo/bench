---
name: dependency-w08-r16
description: |
  Tuning-Station Output Dependency with Core Treatment
---

### Tuning-Station Output Dependency with Core Treatment  
**Purpose**  
Produce `output:tune_unit` by ensuring all prerequisites including core treatment are fulfilled.  

**When to Use**  
Valid when the work order requires `output:tune_unit` as part of its acceptance rule and depends on core treatment workflows.  

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- Requires `output:assemble_unit` and `output:calibrate_bench` for final tuning.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
3. [reuse skill: calibrate_bench | when: calibrate_bench required | provides: calibrate_bench]  
4. [reuse skill: dependency-w08-r01 | when: tune_unit required | provides: tune_unit]  
5. Inspect available_outputs to confirm `output:tune_unit` is present.  
6. Submit via `finish_work_order` to complete the work order.  

**Verification**  
- Confirm `output:tune_unit` is in `available_outputs` post-processing.  
- Ensure all prerequisites (`treat_core`, `assemble_unit`, `calibrate_bench`) are fulfilled.  

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures core treatment compliance.  
- Repeating any step when already completed causes `candidate_void` failure.  

**Output**  
- `output:tune_unit` produced via sequential core treatment, assembly, calibration, and tuning.
