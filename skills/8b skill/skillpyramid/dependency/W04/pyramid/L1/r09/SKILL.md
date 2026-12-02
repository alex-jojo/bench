---
name: dependency-w04-r09
description: |
  Provisional Skill: Product Delivery Workflow
---

### Provisional Skill: Product Delivery Workflow  
**Supported Rules:**  
1. **Core Precondition:** Execute `core-preparation-sequence` to ensure `treat_core` → `form_core` is completed before joint processing.  
2. **Joint Processing:** `activate_joint` → `shape_joint` must precede `assemble_unit` to produce a valid assembly.  
3. **Sequential Dependencies:**  
   - `assemble_unit` requires `activate_joint` and `shape_joint`.  
   - `calibrate_bench` and `tune_unit` are mandatory steps after assembly.  
   - `package_unit` is required before delivery.  
4. **Submission:** Use `deliver` only after all outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available.  

**Observations Establish:**  
- The trajectory successfully completed the product delivery by following the above sequence.  
- `calibrate_bench` and `tune_unit` were critical for acceptance (no evidence of skipping them in this case).  
- `package_unit` was necessary for delivery, as omitting it would leave the product unqualified.  

**Untested Possibilities:**  
- Could `calibrate_bench` or `tune_unit` be omitted in alternative workflows? The evidence does not rule this out, but this instance required them.  
- Could `assemble_unit` be bypassed? No, as `assemble_unit` is explicitly listed as a required output for product acceptance.  

**Unresolved Cases:**  
- The role of `treat_core` (now handled by `core-preparation-sequence`) is untested; it may or may not be functionally required for the final product.  
- Alternative sequences (e.g., tuning before calibration) are not validated here.  

**Applicability:** This skill applies to product delivery orders requiring the listed core and joint processing steps. Always verify acceptance rules for specific output dependencies.

### Workflow  
1. [reuse skill: core-preparation-sequence | when: core preparation is required | provides: treated and formed core]  
2. Execute `activate_joint` to produce `output:activate_joint`.  
3. Execute `shape_joint` using the activated joint to produce `output:shape_joint`.  
4. Execute `assemble_unit` using the shaped joint and core to produce `output:assemble_unit`.  
5. Execute `calibrate_bench` to produce `output:calibrate_bench`.  
6. Execute `tune_unit` to produce `output:tune_unit`.  
7. Execute `package_unit` to produce `output:package_unit`.  
8. Use `deliver` to submit the completed product for acceptance.  

### Inputs / Expected Context  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core` (now generated via `core-preparation-sequence`).  

### Verification  
- `inspect` confirms `output:form_core` (from `core-preparation-sequence`) and all subsequent outputs are present in `available_outputs`.  
- `episode_completed_operations` lists `core-preparation-sequence`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` as completed.  

### Constraints / Guardrails  
- Cannot omit `core-preparation-sequence` or reorder core preparation steps.  
- Reusing `core-preparation-sequence` avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or tuning.
