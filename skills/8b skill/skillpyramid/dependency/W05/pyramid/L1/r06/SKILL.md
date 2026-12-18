---
name: dependency-w05-r06
description: |
  Core Formation and Calibration for Product Acceptance with Atomic Reuse
---

### Core Formation and Calibration for Product Acceptance

**Purpose**  
Produce treated core and calibrated bench for product acceptance, reusing atomic core formation steps.

**When to Use**  
When a work order requires core formation and calibration for product delivery, with optional form_core step.

**Inputs / Expected Context**  
- Starting stock may or may not include `treat_core`  
- Work units available for processing (minimum 2 for `treat_core`, 1 for `calibrate_bench`)  

**Workflow**  
1. [reuse skill: treat-core-formation | when: treat_core is not available | provides: treat_core]  
   - If `treat_core` is not in starting stock, execute `treat_core` to produce it  
2. Execute `calibrate_bench` to generate `calibrate_bench`  
3. Submit using `finish_work_order` once `treat_core` and `calibrate_bench` are available  

**Verification**  
- `inspect` confirms `treat_core` and `calibrate_bench` are in `available_outputs`  
- `finish_work_order` succeeds with both required outputs  

**Constraints / Guardrails**  
- Cannot repeat `treat_core` or `calibrate_bench` without scrapping the workpiece  
- Requires 2 work units for `treat_core` and 1 for `calibrate_bench`  
- `form_core` is optional and not required for submission  

**Output**  
`treat_core` (via atomic reuse) and `calibrate_bench` for product acceptance
