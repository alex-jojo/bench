---
name: dependency-w11-r09
description: |
  Provisional Skill: **Product Delivery Workflow** with Prerequisite Validation
---

### Provisional Skill: **Product Delivery Workflow**

**Established Rules from Observations:**  
- **Required Outputs for Delivery:** The successful delivery of a product necessitates completing the following processing steps in sequence (or via equivalent independent operations):  
  1. `form_core` (produces `output:form_core`)  
  2. `assemble_unit` (produces `output:assemble_unit`)  
  3. `shape_joint` (produces `output:shape_joint`)  
  4. `calibrate_bench` (produces `output:calibrate_bench`)  
  5. `tune_unit` (produces `output:tune_unit`)  
  6. `package_unit` (produces `output:package_unit`)  
  - These steps, combined with pre-existing `output:activate_joint` and `output:treat_core` in starting_stock, satisfy the delivery acceptance rule.  

**Applicability:**  
- The observed sequence demonstrates that completing all six processing steps (with no irreversibly failed operations) and submitting via `deliver` achieves the target.  
- Independent operations (e.g., reordering `calibrate_bench` before `shape_joint`) are permitted by the rules but untested in this case.  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Could `calibrate_bench` be omitted if another tool (e.g., `tune_unit`) compensates?  
  - Are partial overlaps in processing (e.g., combining `form_core` and `treat_core` into a single step) valid?  
- **Ruled Out by Evidence:**  
  - Repeating a completed operation (e.g., re-running `form_core`) would scrap the workpiece, as confirmed by the irreversible failure condition in the rules.  

**Alternative Explanations Preserved:**  
- The observed sequence is one valid path; other sequences meeting the acceptance rule (e.g., parallelizing `shape_joint` and `calibrate_bench`) may exist but are not confirmed by this trajectory.  
- The starting_stock’s pre-existing `output:activate_joint` and `output:treat_core` may not be universal prerequisites—this instance’s success does not generalize to all delivery orders.  

**Note:** This skill is provisional and scoped to the observed conditions. Further testing is required to confirm universality or exceptions.

## Workflow

1. [reuse skill: validate-processing-prerequisites | when: before starting workflow | provides: ensure all prerequisites are validated]  
2. Execute `form_core` (produces `output:form_core`).  
3. Execute `assemble_unit` (produces `output:assemble_unit`).  
4. Execute `shape_joint` (produces `output:shape_joint`).  
5. Execute `calibrate_bench` (produces `output:calibrate_bench`).  
6. Execute `tune_unit` (produces `output:tune_unit`).  
7. Execute `package_unit` (produces `output:package_unit`).  

## Verification
- Confirm all six processing steps are completed without repetition (via `inspect` reports).  
- Ensure `deliver` is called only after all required outputs are present in `available_outputs`.

## Constraints / Guardrails
- Do not execute a processing step if its required inputs are not explicitly present in `available_outputs`.  
- Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece and end the order.  
- Prerequisite validation must occur before any processing step that depends on prior outputs (e.g., `assemble_unit` requires `form_core`).
