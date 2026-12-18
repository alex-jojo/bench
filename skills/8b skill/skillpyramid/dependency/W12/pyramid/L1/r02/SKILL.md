---
name: dependency-w12-r02
description: |
  Formed Core Production Workflow using direct tool application
---

### Provisional Skill: Formed Core Production Workflow  
**Supported Rules:**  
1. **Prerequisite Dependency:** The `form_core` tool requires the `treated_core` output as an input (already present in starting_stock).  
2. **Inspection Validation:** After executing `form_core`, an inspection confirms the availability of `output:form_core` and `output:treat_core` (no additional steps needed for `treat_core`).  
3. **Submission Rule:** For a local order targeting `output:form_core`, use `finish_work_order` upon successful production, as `deliver` is reserved for product/delivery orders requiring multiple outputs.  

**Applicability:**  
- Valid for work orders with a target of `output:form_core` and starting_stock containing `output:treat_core`.  
- Requires exactly one call to `form_core` and one call to `finish_work_order` (no intermediate steps needed).  

**Unresolved Cases:**  
- **Alternative Tool Order:** If `calibrate_bench` or other tools were required, the evidence does not confirm their necessity here.  
- **Resource Constraints:** The trajectory does not test scenarios with insufficient work units (e.g., `work_units` dropped below 1 during processing).  

**Cited Observations:**  
- `form_core` succeeded with `output:form_core` and `output:treat_core` available post-processing.  
- `finish_work_order` accepted the target without requiring additional outputs, confirming it is the correct submission tool for this scope.  

**Note:** This skill is specific to the observed case and does not generalize to orders requiring multiple outputs (e.g., packaging or assembly).

## Purpose
Produce a formed core by directly applying the form_core tool when inputs are available.

## When to Use
- Target deliverable requires `output:form_core`
- Starting stock contains `output:treat_core`
- No prerequisite processing steps are needed

## Inputs / Expected Context
- `output:treat_core` from starting_stock
- No prior processing operations listed in starting_stock

## Workflow
1. [reuse skill: direct-tool-application | when: `output:treat_core` available | provides: `output:form_core`]
2. Confirm `output:form_core` is available in available_outputs
3. Submit the completed output via `finish_work_order`

## Verification
- Confirm `output:form_core` is present in available_outputs
- Validate submission success via inspection
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when `output:treat_core` is present in starting_stock
- Cannot handle workflows requiring intermediate steps (e.g., calibration)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- `output:form_core`
- Submission confirmation via `finish_work_order`
