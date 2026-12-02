---
name: sequential-processing-for-product-delivery
description: |
  Standardized workflow for product delivery tasks requiring sequential execution of core formation, joint shaping, calibration, assembly, tuning, and packaging steps.
---

### Sequential Processing for Product Delivery

**Purpose**  
Define a standardized workflow for product delivery tasks that require sequential execution of core formation, joint shaping, calibration, assembly, tuning, and packaging steps to meet acceptance criteria.

**When to Use**  
This pattern applies to work orders targeting product delivery where the acceptance rule requires all outputs in the sequence: `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`. It assumes starting stock includes `activate_joint` and `treat_core` as prerequisites.

**Inputs / Expected Context**  
- Starting stock must include `output:activate_joint` and `output:treat_core`.  
- Acceptance rule requires all outputs in the sequence: `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, and `deliver`.  
- No prior processing has been performed on the core or joint components.

**Workflow**  
1. **Core Formation**: Execute `form_core` to produce `output:form_core` (requires `output:treat_core` from starting stock).  
2. **Joint Shaping**: Run `shape_joint` to generate `output:shape_joint` (requires `output:activate_joint` from starting stock).  
3. **Assembly**: Apply `assemble_unit` to create `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`).  
4. **Calibration**: Use `calibrate_bench` to produce `output:calibrate_bench` (required for subsequent steps).  
5. **Tuning**: Execute `tune_unit` to generate `output:tune_unit` (requires `output:assemble_unit` and `output:calibrate_bench`).  
6. **Packaging**: Run `package_unit` to create `output:package_unit` (requires all prior outputs).  
7. **Delivery**: Submit via `deliver` to complete the product delivery task (requires all outputs in the sequence).

**Verification**  
- Confirm `inspect` reports all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available before final submission.  
- Validate `deliver` succeeds only after all intermediate outputs are completed.

**Constraints / Guardrails**  
- Repeating a completed operation (e.g., reusing `shape_joint` after it was already processed) permanently scraps the workpiece.  
- Omitting any step (e.g., skipping `calibrate_bench`) prevents delivery due to missing prerequisites.  
- Starting stock must include `output:activate_joint` and `output:treat_core`; their absence requires prior processing steps.  

**Output**  
A fully processed product meeting the delivery acceptance rule, with all intermediate outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) completed and ready for submission.
