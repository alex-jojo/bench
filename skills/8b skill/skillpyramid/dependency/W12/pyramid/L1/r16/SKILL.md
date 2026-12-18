---
name: dependency-w12-r16
description: |
  Package a unit after ensuring prerequisite assembly is complete
---

### Package Unit with Assembly Prerequisite

## Purpose
Execute the package_unit tool only after confirming the required assemble_unit output is available, aligning with direct-tool-application patterns.

## When to Use
- Target deliverable requires packaging
- assemble_unit output is confirmed complete
- No conflicting processing rules or prerequisites are observed

## Inputs / Expected Context
- assemble_unit output must be present in available_outputs
- No prior processing operations listed in starting_stock that conflict with this workflow

## Workflow
1. Verify assemble_unit is available in available_outputs
2. [reuse skill: direct-tool-application | when: assemble_unit available | provides: package_unit execution]
3. Confirm package_unit output is present in available_outputs
4. Submit the completed output via finish_work_order or deliver as appropriate

## Verification
- Confirm package_unit output is present in available_outputs
- Validate submission success via inspection or delivery acceptance
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when assemble_unit is confirmed complete
- Cannot handle workflows requiring intermediate steps
- Does not account for hidden dependencies not detected in starting_stock

## Output
- package_unit output
- Submission confirmation via finish_work_order or deliver
