---
name: dependency-w12-r08
description: |
  Provisional Skill: Sequential Processing for Product Delivery
---

### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Dependency Chain:** If the starting stock includes `treated_core`, `formed_core`, and `activated_joint`, the sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is required to meet the delivery target.  
2. **Acceptance Condition:** The `deliver` tool can be used only after all outputs in the product acceptance rule (implied by the terminal success) are available.  

**Observations Establish:**  
- The trajectory confirms that the listed steps complete successfully with the given starting stock, consuming 5 work units and 6 calls.  
- The `deliver` tool succeeds when the workpiece includes outputs from `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` (alongside the pre-existing core and joint outputs).  

**Untested Possibility:**  
- A different order of independent operations (e.g., `tune_unit` before `calibrate_bench`) might still work, but this trajectory does not test such alternatives.  

**Evidence Rules Out:**  
- Reusing pre-existing outputs (e.g., skipping `shape_joint` if `activated_joint` is present) would fail, as the trajectory explicitly includes `shape_joint` as a required step.  

**Alternative Explanations:**  
- The success could depend on unobserved constraints (e.g., timing or resource limits), but the trajectory provides no evidence to rule out this possibility.

## Purpose
Execute a sequence of direct tool applications to complete a product delivery workflow, ensuring all required outputs are generated in the correct order.

## When to Use
- Starting stock includes `treated_core`, `formed_core`, and `activated_joint`
- Target deliverable requires sequential tool execution without intermediate processing
- No unobserved dependencies or prerequisites are present

## Inputs / Expected Context
- Starting stock with `treated_core`, `formed_core`, and `activated_joint`
- Available work units (minimum 5)
- No conflicting processing rules or prerequisites

## Workflow
1. [reuse skill: direct-tool-application | when: shape_joint | provides: shaped joint]
2. [reuse skill: direct-tool-application | when: assemble_unit | provides: assembled unit]
3. [reuse skill: direct-tool-application | when: calibrate_bench | provides: calibrated fixture]
4. [reuse skill: direct-tool-application | when: tune_unit | provides: tuned unit]
5. [reuse skill: direct-tool-application | when: package_unit | provides: packaged unit]
6. Execute `deliver` when all required outputs are available

## Verification
- Confirm all tool outputs are present in available_outputs
- Validate delivery acceptance via inspection or delivery success
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Requires exact input conditions to be met
- Cannot handle workflows with unobserved dependencies
- Must execute tools in specified sequence
- Relies on `direct-tool-application` for individual tool execution

## Output
- Completed product with all required outputs
- Delivery confirmation via `deliver` tool
