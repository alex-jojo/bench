---
name: dependency-w01-r07
description: |
  Assemble product-nova using direct single-output processing for core and joint operations
---

### Provisional Skill: Product-Nova Assembly Protocol  
**Purpose**  
Assemble a product-nova by sequentially executing direct single-output processing for core and joint operations, then finalizing with tuning and submission.

**When to Use**  
- Requires assembling a product-nova with core and joint components  
- Starting stock includes `form_core`, `calibrate_bench`, and `treat_core`  
- No prerequisites for direct processing steps  

**Inputs / Expected Context**  
- Starting stock: `form_core`, `calibrate_bench`, `treat_core`  
- Available tools: `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`  
- No dependencies between direct processing steps  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: activate_joint | provides: activate_joint]  
2. [reuse skill: direct-single-output-processing | when: shape_joint | provides: shape_joint]  
3. [reuse skill: direct-single-output-processing | when: assemble_unit | provides: assemble_unit]  
4. [reuse skill: direct-single-output-processing | when: tune_unit | provides: tune_unit]  
5. Submit using `finish_work_order` after confirming all outputs are available  

**Verification**  
- Confirm `activate_joint`, `shape_joint`, `assemble_unit`, and `tune_unit` appear in `available_outputs`  
- Ensure no prerequisites were missing for direct processing steps  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable when starting stock includes `form_core`, `calibrate_bench`, and `treat_core`  
- Fails if any direct processing step's prerequisite is missing  
- Does not handle packaging or alternative processing sequences  

**Output**  
- Completed `product-nova` with all required outputs: `form_core`, `calibrate_bench`, `treat_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`
