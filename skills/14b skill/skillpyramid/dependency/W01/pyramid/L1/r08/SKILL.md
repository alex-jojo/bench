---
name: dependency-w01-r08
description: |
  Provisional Skill: **Assembly and Calibration Sequence for Product Delivery**
---

### Provisional Skill: **Assembly and Calibration Sequence for Product Delivery**

**Supported Rules & Observations:**  
- The trajectory confirms that **shaping the joint** (`shape_joint`), **assembling the unit** (`assemble_unit`), **calibrating the bench** (`calibrate_bench`), **tuning the unit** (`tune_unit`), and **packaging the unit** (`package_unit`) are required steps to prepare a product for delivery.  
- **Deliver** (`deliver`) was the final valid submission tool, indicating that all acceptance rules for the product were satisfied after these steps.  
- Starting stock included pre-existing outputs (`treated_core`, `formed_core`, `activated_joint`), so no redundant processing was needed for these components.  

**Applicability:**  
- This sequence applies when the workpiece already has core and joint outputs, and the target is delivery. Independent operations (e.g., `calibrate_bench`) can be reordered if prerequisites are met.  

**Unresolved Cases & Alternatives:**  
- **Untested Possibility:** Could `calibrate_bench` be deferred until after `tune_unit`? The evidence does not rule this out.  
- **Evidence-Ruled-Out Possibility:** Repeating a completed operation (e.g., re-running `shape_joint`) would scrap the workpiece, as observed in the rules.  
- A single trajectory cannot confirm if shorter sequences (e.g., skipping `calibrate_bench`) might also succeed under different starting conditions.  

**Preserved Explanations:**  
- The success here may depend on the pre-existing starting stock. In other cases, `form_core` or `treat_core` might be required.  
- The order of independent operations (e.g., `assemble_unit` vs. `calibrate_bench`) may vary, but this instance shows one valid path.

## Workflow
1. [reuse skill: direct-tool-execution | when: shape_joint | provides: shaped joint output]  
2. Execute `assemble_unit` after verifying prerequisites via prerequisite-validation  
3. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrated fixture output]  
4. Execute `tune_unit` after verifying prerequisites via prerequisite-validation  
5. Execute `package_unit` after verifying prerequisites via prerequisite-validation  
6. Submit via `deliver` when all required outputs are available  

## Verification
- Outputs from direct-tool-execution (`shaped_joint`, `calibrated_bench`) are available in available_outputs  
- All prerequisite checks for `assemble_unit`, `tune_unit`, and `package_unit` pass via prerequisite-validation  
- Final deliverable meets product acceptance criteria  

## Constraints / Guardrails
- Direct-tool-execution steps must not be repeated (scraps workpiece)  
- Prerequisite-validation must succeed before executing dependent operations  
- Cannot reorder operations with explicit dependency relationships

## Output
- `shaped_joint`
- `calibrated_bench`
- `assembled_unit`
- `tuned_unit`
- `packaged_unit`
