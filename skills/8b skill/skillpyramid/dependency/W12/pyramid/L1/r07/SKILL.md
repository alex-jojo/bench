---
name: dependency-w12-r07
description: |
  Sequential Processing for Product Acceptance with Direct Tool Reuse
---

### Sequential Processing for Product Acceptance with Direct Tool Reuse  
**Supported Rules:**  
- **Core Formation and Treatment:** `form_core` and `treat_core` must precede `assemble_unit` to produce a valid core assembly.  
- **Joint and Fixture Prerequisites:** `shape_joint` and `calibrate_bench` (already in starting stock) are foundational for subsequent steps.  
- **Final Submission:** `finish_work_order` requires all outputs from `tune_unit`, `form_core`, `treat_core`, and `assemble_unit` to meet the "product-orion" acceptance rule.  

**Applicability:**  
This sequence is valid for product acceptance when starting stock includes `shape_joint`, `activate_joint`, and `calibrate_bench`. The steps ensure all required outputs are generated before submission.  

**Unresolved Cases:**  
- **Alternative Orderings:** Could `tune_unit` or `treat_core` be reordered without compromising success? The evidence does not test this.  
- **Missing Prerequisites:** If `form_core` or `treat_core` were omitted, the acceptance rule would fail (untested).  
- **Resource Constraints:** The trajectory assumes sufficient work units (24 → 20 spent); failures due to resource exhaustion are not observed here.  

**Observations:**  
- The trajectory confirms that completing `tune_unit`, `treat_core`, `form_core`, and `assemble_unit` in sequence, followed by `finish_work_order`, achieves success.  
- No irreversible failures occurred, and the submission tool was correctly applied.  

**Caveats:**  
This skill is provisional and applies only to the observed conditions. Other configurations (e.g., missing starting stock, different acceptance rules) may require adjustments.

## Purpose
Execute sequential tool applications with direct tool reuse to achieve product acceptance, ensuring all required outputs are generated before submission.

## When to Use
- Target deliverable requires a product-orion acceptance rule
- Starting stock includes `shape_joint`, `activate_joint`, and `calibrate_bench`
- All required tool outputs must be generated in sequence

## Inputs / Expected Context
- Starting stock: `shape_joint`, `activate_joint`, `calibrate_bench`
- Available work units (minimum 24)
- No prior processing operations listed in starting_stock

## Workflow
1. [reuse skill: direct-tool-application | when: form_core | provides: form_core output]
2. [reuse skill: direct-tool-application | when: treat_core | provides: treat_core output]
3. [reuse skill: direct-tool-application | when: assemble_unit | provides: assemble_unit output]
4. [reuse skill: direct-tool-application | when: tune_unit | provides: tune_unit output]
5. Execute `finish_work_order` to submit all required outputs

## Verification
- Confirm `form_core`, `treat_core`, `assemble_unit`, and `tune_unit` outputs are present in available_outputs
- Validate submission success via inspection or delivery acceptance
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when no prerequisites are observed in starting_stock
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- Required tool outputs: `form_core`, `treat_core`, `assemble_unit`, `tune_unit`
- Submission confirmation via `finish_work_order`
