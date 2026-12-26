---
name: structured-product-assembly-delivery-workflow
description: |
  High-Level Abstract Workflow for Sequential Product Assembly and Delivery
---

# Structured Product Assembly and Delivery Workflow  

## Purpose  
Define the hierarchical composition of lower-level skills required to produce and deliver a qualified product, ensuring all acceptance rules are satisfied through a structured sequence of six mandatory processing steps.  

## When to Use  
When the target is to "Produce and deliver one qualified product" and the submission tool is `deliver`. This workflow applies when the acceptance rules require all outputs from six mandatory processing steps, regardless of pre-existing starting stock.  

## Inputs / Expected Context  
- Starting stock may include pre-processed outputs like `output:activate_joint` or `output:treat_core`, but these do not replace the need for `form_core`.  
- No prior completion of the six mandatory steps (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).  

## Workflow  
1. **Core Formation**: Execute `form_core` to generate the formed core output, even if `treat_core` is pre-existing.  
2. **Joint Shaping**: Run `shape_joint` to produce the shaped joint output, requiring `output:activate_joint` as a prerequisite.  
3. **Unit Assembly**: Execute `assemble_unit` to prepare the unit for calibration and tuning.  
4. **Fixture Calibration**: Complete `calibrate_bench` to ensure the fixture is ready for downstream operations.  
5. **Unit Tuning**: Run `tune_unit` to finalize unit adjustments.  
6. **Packaging**: Execute `package_unit` to prepare the product for delivery.  
7. **Delivery**: Submit via `deliver` only after all six processing steps are completed and all acceptance-rule outputs are present.  

## Verification  
- Confirm that all six processing steps (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are listed in `episode_completed_operations`.  
- Ensure `deliver` is called only after all outputs are available and acceptance rules are satisfied.  

## Constraints / Guardrails  
- Repeating any completed processing step will scrap the workpiece.  
- `deliver` must be the final action; intermediate submissions (e.g., `finish_work_order`) are invalid for this workflow.  
- The order of independent steps (e.g., `calibrate_bench` vs. `tune_unit`) may be flexible but must respect dependencies (e.g., `assemble_unit` requires prior shaping).  

## Output  
A qualified product meeting all acceptance rules, delivered via the `deliver` tool after completing the six mandatory processing steps in sequence.
