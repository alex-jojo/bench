---
name: dependency-w11-r03
description: |
  Direct Activation for Joint Output with Prerequisite Validation
---

# Direct Activation for Joint Output with Prerequisite Validation

## Purpose  
Execute `activate_joint` directly when no prior processing is required, with explicit validation of prerequisites to ensure safe execution.

## When to Use  
When the target is `output:activate_joint` and the workpiece starts with unprocessed stock (no prior operations), ensuring prerequisites are validated before execution.

## Inputs / Expected Context  
- Unprocessed workpiece (as per `starting_stock`)  
- `inspect` tool to check `available_outputs`  
- [reuse skill: validate-processing-prerequisites | when: no prior processing required | provides: confirmation of prerequisite status]

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: no prior processing required | provides: confirmation of prerequisite status]  
2. Use `inspect` to confirm `available_outputs` matches starting stock (no processed outputs).  
3. Execute `activate_joint` directly to produce `output:activate_joint`.  
4. Use `finish_work_order` to submit the local output.  

## Verification  
- `inspect` confirms no prior outputs exist in `available_outputs`.  
- `validate-processing-prerequisites` confirms no required inputs are missing.  
- `output:activate_joint` is present after execution.  

## Constraints / Guardrails  
- Reuse validation skill explicitly before executing `activate_joint`.  
- Do not assume prerequisites are always absent; validation confirms this state.  
- Avoid repeating `activate_joint` after completion to prevent workpiece scrapping.  

## Output  
`output:activate_joint` produced directly after confirming no prerequisites are required.
