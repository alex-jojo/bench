---
name: dependency-w01-r20
description: |
  Ensure all required outputs are completed before delivery, including direct processing of single-output steps like packaging
---

### Provisional Skill: Delivery Requires Complete Assembly and Packaging with Direct Processing

**Purpose**  
Ensure all required outputs are completed before delivery, including direct processing of single-output steps like packaging.

**When to Use**  
- Final delivery steps require all outputs in the product acceptance rule  
- Missing outputs like `package_unit` prevent successful submission  
- Single-output processing steps need atomic execution without prerequisites  

**Inputs / Expected Context**  
- All outputs in the product acceptance rule (assemble_unit, package_unit, tune_unit, calibrate_bench, form_core, shape_joint, treat_core, activate_joint)  
- Starting stock with no pre-existing outputs for missing steps  
- Dedicated tools available for single-output processing (e.g., `package_unit`)  

**Workflow**  
1. Complete all required outputs via direct processing:  
   [reuse skill: direct-single-output-processing | when: package_unit required | provides: packaging-station output]  
2. Verify all outputs are available via `inspect`  
3. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `package_unit` appears in `available_outputs` after reuse  
- Ensure all 8 required outputs are present before submission  
- Validate `finish_work_order` succeeds without missing prerequisites  

**Constraints / Guardrails**  
- Must execute direct-single-output-processing for missing single-output steps  
- Fails if any required output is missing from the acceptance rule  
- Cannot handle sequential workflows or multi-step dependencies  

**Output**  
- All required outputs (assemble_unit, package_unit, tune_unit, calibrate_bench, form_core, shape_joint, treat_core, activate_joint)  
- Successful delivery via `finish_work_order` with complete product acceptance
