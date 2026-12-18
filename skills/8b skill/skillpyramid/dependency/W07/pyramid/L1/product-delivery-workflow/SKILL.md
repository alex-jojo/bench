---
name: product-delivery-workflow
description: |
  High-level workflow for product delivery requiring sequential processing of core formation, assembly, calibration, tuning, packaging, and final delivery.
---

### Product Delivery Workflow

**Purpose**  
Define a standardized procedural schema for delivering products by sequentially executing core formation, assembly, calibration, tuning, packaging, and final delivery steps.

**When to Use**  
Valid for product delivery orders requiring all outputs in the acceptance rule, including `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, and pre-existing `activate_joint`/`shape_joint` from starting stock.

**Inputs / Expected Context**  
- Starting stock containing `activate_joint`, `shape_joint`, and `treat_core`  
- Acceptance rule requiring all outputs from `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`  
- Sufficient work units (minimum 24) for sequential processing  

**Workflow**  
1. **Core Formation**: Execute `form_core` to produce `output:form_core` (prerequisite for assembly)  
2. **Joint Activation**: Use `activate_joint` to generate `output:activate_joint` (required for assembly)  
3. **Joint Shaping**: Run `shape_joint` to create `output:shape_joint` (required for assembly)  
4. **Unit Assembly**: Perform `assemble_unit` using `form_core` and shaped joint outputs  
5. **Fixture Calibration**: Calibrate the bench with `calibrate_bench` to ensure precision  
6. **Tuning**: Execute `tune_unit` to finalize functional readiness  
7. **Packaging**: Complete `package_unit` to prepare the product for delivery  
8. **Delivery**: Use `deliver` to submit the product when all required outputs are available  

**Verification**  
Confirm all outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs` before invoking `deliver`. Inspection must validate each step's success.  

**Constraints / Guardrails**  
- Strict sequential execution: Missing any step (e.g., skipping `calibrate_bench`) invalidates the delivery acceptance rule  
- No parallel processing: Steps must follow the defined order to avoid prerequisite failures  
- Resource limits: Requires at least 24 work units for the full workflow  
- Starting stock must include `activate_joint` and `shape_joint` for pre-qualified inputs  

**Output**  
A fully processed product meeting the delivery acceptance rule with all required outputs available for submission via `deliver`.
