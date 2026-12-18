---
name: dependency-w12-r18
description: |
  Provisional Skill: Product-orion Acceptance Requires All Specified Outputs via Direct Tool Applications
---

### Provisional Skill: Product-orion Acceptance Requires All Specified Outputs via Direct Tool Applications

**Supported Rules:**  
- A product-orion deliverable requires all outputs in its acceptance rule to be completed through direct tool applications.  
- The submission tool (`finish_work_order`) must be used only when all required outputs are available.  
- Missing or incomplete processing steps (e.g., `assemble_unit`, `package_unit`, or others) can lead to rejection, even if most steps are completed.  

**Observations:**  
- The trajectory completed 5 out of 6 required outputs (`treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`) but failed to submit.  
- The terminal cause was `publication_rejected`, indicating the acceptance rule was unmet.  
- The `starting_stock` included the `activate_joint` output, which was not used in the steps.  

**Unresolved Cases:**  
- The missing sixth output could be either `assemble_unit` or `package_unit` (or another unobserved step).  
- The exact acceptance rule for `product-orion` is not explicitly defined in the context, leaving ambiguity about which output was missing.  

**Alternative Explanations:**  
- The rejection might stem from an unlisted dependency (e.g., a hidden rule requiring `activate_joint` to be used).  
- The order might require a different sequence of operations (e.g., `calibrate_bench` before `form_core`).  

**Applicability:**  
This skill applies to instances where a product deliverable requires all listed outputs. It does not establish an "always" rule but highlights the necessity of verifying completeness before submission.

## Purpose
Ensure product-orion deliverability by executing required tools via direct applications when inputs are available.

## When to Use
- Target deliverable requires tool-based outputs (e.g., `treat_core`, `shape_joint`, `form_core`)
- Starting stock includes necessary inputs for direct tool execution
- No conflicting processing rules or prerequisites are observed

## Inputs / Expected Context
- Required tool outputs from direct-tool-application (e.g., `output:treat_core`, `output:shape_joint`)
- Available inputs for tool execution (if applicable)
- No prior processing operations listed in starting_stock

## Workflow
1. [reuse skill: direct-tool-application | when: treat_core input available | provides: treat_core output]
2. [reuse skill: direct-tool-application | when: shape_joint input available | provides: shape_joint output]
3. [reuse skill: direct-tool-application | when: calibrate_bench input available | provides: calibrate_bench output]
4. [reuse skill: direct-tool-application | when: tune_unit input available | provides: tune_unit output]
5. [reuse skill: direct-tool-application | when: form_core input available | provides: form_core output]
6. Verify all required outputs are present in available_outputs
7. Submit via `finish_work_order` when all acceptance rule outputs are completed

## Verification
- Confirm all tool outputs are present in available_outputs
- Validate submission success via inspection or delivery acceptance
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when no prerequisites are observed in starting_stock
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- Required tool outputs from direct-tool-application (e.g., `output:treat_core`, `output:shape_joint`)
- Submission confirmation via `finish_work_order`
