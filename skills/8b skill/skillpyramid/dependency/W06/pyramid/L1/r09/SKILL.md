---
name: dependency-w06-r09
description: |
  Sequential Processing for Product Delivery with Joint Shaping Reuse
---

### Sequential Processing for Product Delivery with Joint Shaping Reuse  
**Supported Rules:**  
1. **Core Formation First:** `form_core` must precede assembly and calibration.  
   - Observed: `form_core` was processed first, enabling subsequent steps.  
   - Untested: Could `form_core` be optional in other configurations? Evidence rules out its absence here.  

2. **Joint Shaping Before Assembly:** `shape_joint` must precede `assemble_unit`.  
   - Observed: `shape_joint` was completed before `assemble_unit`.  
   - Alternative: Could joint shaping be parallelized? Not observed, but not ruled out.  

3. **Calibration and Tuning as Prerequisites:** `calibrate_bench` and `tune_unit` must occur before packaging.  
   - Observed: Both were processed before `package_unit`.  
   - Untested: Could tuning bypass calibration? Evidence rules this out in this case.  

4. **Final Packaging and Delivery:** All outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are required for delivery.  
   - Observed: `deliver` was executed only after all six outputs were available.  
   - Alternative: Could delivery accept partial outputs? Evidence rules this out here.  

**Applicability:**  
- Applies to product delivery orders requiring `delivered` as the target.  
- Assumes starting stock includes `activate_joint` and `treat_core` (as in this case).  

**Unresolved Cases:**  
- Could `calibrate_bench` be omitted if `assemble_unit` is skipped? Not tested here.  
- Could `tune_unit` be merged with `assemble_unit`? Not observed, but not ruled out.  

**Caveats:**  
- This sequence is optimal for the observed conditions but may not generalize to all configurations.  
- Reordering steps (e.g., tuning before calibration) could fail, as seen in the terminal outcome.

## Purpose
Produce a deliverable product by sequentially executing core formation, joint shaping, assembly, calibration, tuning, and packaging operations.

## When to Use
When the target output is `output:deliver` and the starting_stock includes `output:activate_joint`, `output:treat_core`, and all required intermediate outputs.

## Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.
- `output:treat_core` must be present in starting_stock.
- `output:form_core` must be available from prior processing.
- `output:calibrate_bench` must be available from prior processing.
- `output:tune_unit` must be available from prior processing.
- `output:assemble_unit` must be available from prior processing.

## Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
2. Run `form_core` to produce `output:form_core`.
3. Run `assemble_unit` to produce `output:assemble_unit`.
4. Run `calibrate_bench` to produce `output:calibrate_bench`.
5. Run `tune_unit` to produce `output:tune_unit`.
6. Run `package_unit` to produce `output:package_unit`.
7. Run `deliver` to submit the final product.

## Verification
Check that all required outputs (`output:shape_joint`, `output:form_core`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are available in `available_outputs` before executing `deliver`.

## Constraints / Guardrails
- This operation is single-use; repeating any step after success will scrap the workpiece.
- Requires all prerequisite outputs to be available in starting_stock or through prior processing.
- `shape_joint` must be executed before `assemble_unit` to satisfy workflow dependencies.

## Output
- `output:deliver` produced by the delivery station.
