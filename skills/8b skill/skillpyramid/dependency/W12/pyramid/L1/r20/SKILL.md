---
name: dependency-w12-r20
description: |
  Skill: Packaging as a Required Precondition for Delivery
---

### Skill: Packaging as a Required Precondition for Delivery  
**Supported Rules:**  
- **Delivery requires packaging-station output** (`output:package_unit`) as part of the product acceptance rule.  
- **Independent operations** like `calibrate_bench`, `tune_unit`, and `assemble_unit` can be reordered but are not prerequisites for delivery.  
- **Missing packaging** directly causes delivery rejection, as evidenced by the terminal `publication_rejected` outcome despite completing 5/6 required outputs.  

**Observations Establish:**  
- The trajectory failed to call `package_unit`, resulting in its absence from `available_outputs` at delivery.  
- The `deliver` tool’s rejection confirms that packaging is mandatory for delivery acceptance.  

**Unresolved Cases:**  
- **Alternative explanation:** Could the delivery rule require additional outputs (e.g., `treat_core` or `form_core`)? The evidence rules this out, as those outputs were present.  
- **Untested possibility:** Could packaging be optional in other configurations? This instance’s outcome does not generalize to "always" or "never" rules.  

**Applicability:**  
This skill applies to product delivery orders where `package_unit` is explicitly required. Reorder `package_unit` before `deliver` to avoid rejection.

## Purpose
Ensure packaging-station output is available before delivery by reusing direct tool application for package_unit.

## When to Use
- Target deliverable requires `package_unit` output
- Starting stock includes necessary inputs for direct tool application
- No conflicting processing rules or prerequisites are observed

## Inputs / Expected Context
- Required tool: `package_unit`
- Available input for the tool (if applicable)
- No prior processing operations listed in starting_stock

## Workflow
1. Verify the required input is available in starting_stock or previous outputs  
2. [reuse skill: direct-tool-application | when: package_unit is available | provides: package_unit output]  
3. Confirm the tool's output is present in available_outputs  
4. Submit the completed output via `deliver` as appropriate  

## Verification
- Confirm the tool's output (`output:package_unit`) is present in available_outputs  
- Validate delivery acceptance via inspection or delivery acceptance  
- Ensure no unnecessary processing steps were executed  

## Constraints / Guardrails
- Only applicable when no prerequisites are observed in starting_stock  
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)  
- Does not account for hidden dependencies not detected in starting_stock  

## Output
- Directly produced tool output (`output:package_unit`)  
- Delivery confirmation via `deliver`
