---
name: dependency-w06-r10
description: |
  Provisional Skill: **Core-Processing and Assembly Sequence for Product Delivery**
---

### Provisional Skill: **Core-Processing and Assembly Sequence for Product Delivery**

**Established Rules from Observations:**  
- The workpiece must undergo **core treatment (`treat_core`)** and [reuse skill: form-core-output | when: needed | provides: output:form_core] to generate foundational components.  
- **Joint shaping (`shape_joint`)** and **fixture calibration (`calibrate_bench`)** are required to prepare structural and operational interfaces.  
- **Assembly (`assemble_unit`)**, **tuning (`tune_unit`)**, and **packaging (`package_unit`)** finalize the product.  
- **Delivery (`deliver`)** is valid only after all seven intermediate outputs are completed, as confirmed by the terminal success.  

**Applicability:**  
- Starting with the pre-existing **activated joint** (from `starting_stock`), the sequence of steps in the trajectory demonstrates a valid path to delivery.  
- Independent operations (e.g., `calibrate_bench` before `assemble_unit`) are permissible, as the order of legal operations is flexible.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., skipping `calibrate_bench` if redundant) or combined steps (e.g., `treat_core` and [reuse skill: form-core-output | when: needed | provides: output:form_core] in reverse order) are not ruled out by this single example.  
- **Evidence-Ruled-Out Cases:** Repeating a completed operation (e.g., re-running `treat_core`) is invalid, as it would scrap the workpiece (per public instructions).  

**Preserved Explanations:**  
- The trajectory confirms that all seven processing steps are necessary for delivery in this instance, but a single example cannot confirm universal "always" or "never" rules.  
- The **activated joint** is a prerequisite, but no evidence exists to confirm whether other starting stocks (e.g., missing this output) would require additional steps.  

**Skill Summary:**  
To deliver a qualified product, complete `treat_core`, [reuse skill: form-core-output | when: needed | provides: output:form_core], `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` in any order after the pre-existing activated joint. Submit via `deliver` only when all outputs are present. Avoid repeating operations or submitting prematurely.

## Workflow
1. [reuse skill: form-core-output | when: needed | provides: output:form_core]
2. Execute `treat_core` to produce `output:treat_core`.
3. Execute `shape_joint` to produce `output:shape_joint`.
4. Execute `calibrate_bench` to produce `output:calibrate_bench`.
5. Execute `assemble_unit` to produce `output:assemble_unit`.
6. Execute `tune_unit` to produce `output:tune_unit`.
7. Execute `package_unit` to produce `output:package_unit`.
8. Confirm all required outputs are present via inspection.
9. Submit via `deliver` when all seven outputs are confirmed.
