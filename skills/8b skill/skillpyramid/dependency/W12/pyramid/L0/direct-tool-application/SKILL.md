---
name: direct-tool-application
description: |
  Apply a tool directly to produce its output without prerequisite processing, given the required input is available. Combines functionality from both direct-tool-application and direct-tool-application-without-prerequisites.
---

### Direct Tool Application

## Purpose
Invoke a tool directly to generate its output, bypassing prerequisite steps when the required input is already present. Combines workflows from both source skills into a single canonical implementation.

## When to Use
- Target deliverable requires a tool's output (e.g., `treat_core`, `activate_joint`, `shape_joint`)
- Starting stock includes the necessary input (e.g., `output:activate_joint` for `shape_joint`)
- No conflicting processing rules or prerequisites are observed

## Inputs / Expected Context
- Required tool (e.g., `treat_core`, `activate_joint`, `shape_joint`)
- Available input for the tool (if applicable, e.g., `output:activate_joint` for `shape_joint`)
- No prior processing operations listed in starting_stock

## Workflow
1. Verify the required input is available in starting_stock or previous outputs  
2. Execute the specified tool (e.g., `treat_core`, `activate_joint`, `shape_joint`)  
3. Confirm the tool produces its output (e.g., `output:treat_core`, `output:activate_joint`, `output:shape_joint`)  
4. Submit the completed output via `finish_work_order` or `deliver` as appropriate

## Verification
- Confirm the tool's output is present in available_outputs  
- Validate submission success via inspection or delivery acceptance  
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when no prerequisites are observed in starting_stock  
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)  
- Does not account for hidden dependencies not detected in starting_stock  
- Must ensure input availability before execution  
- Cannot handle tools with conditional prerequisites  

## Output
- Directly produced tool output (e.g., `output:treat_core`, `output:activate_joint`, `output:shape_joint`)  
- Submission confirmation via `finish_work_order` or `deliver`
