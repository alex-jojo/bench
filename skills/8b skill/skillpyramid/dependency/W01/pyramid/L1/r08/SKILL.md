---
name: dependency-w01-r08
description: |
  Sequential Processing for Product Delivery with Direct Processing Reuse
---

### Sequential Processing for Product Delivery with Direct Processing Reuse  
**Purpose**  
Execute a sequence of direct single-output processing steps followed by delivery, leveraging reusable atomic operations for individual tasks.

**When to Use**  
- Requires sequential execution of direct single-output processing (e.g., `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`)  
- Starting stock includes `form_core`, `treat_core`, and `activate_joint`  
- Delivery acceptance requires all outputs from `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`  

**Inputs / Expected Context**  
- Starting stock: `form_core`, `treat_core`, `activate_joint`  
- No prerequisites for direct processing steps (as per acceptance rules)  
- Dedicated tools available for each target output (e.g., `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`)  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: shape_joint | provides: shape_joint]  
2. [reuse skill: direct-single-output-processing | when: assemble_unit | provides: assemble_unit]  
3. [reuse skill: direct-single-output-processing | when: calibrate_bench | provides: calibrate_bench]  
4. [reuse skill: direct-single-output-processing | when: tune_unit | provides: tune_unit]  
5. [reuse skill: direct-single-output-processing | when: package_unit | provides: package_unit]  
6. Submit using `finish_work_order` to complete delivery  

**Verification**  
- Confirm all target outputs appear in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for single-output targets with no prerequisites  
- Fails if prerequisites are missing or multiple outputs are required  
- Maintains sequential dependencies between direct processing steps  

**Output**  
- All required outputs for delivery: `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`  
- Completion via `finish_work_order` for delivery acceptance
