---
name: dependency-w11-r06
description: |
  Calibrate Fixture for Target Output with Prerequisite Validation
---

# Calibrate Fixture for Target Output

## Purpose  
Produce the `output:calibrate_bench` (calibrated fixture) by executing the `calibrate_bench` tool, with prerequisite validation delegated to the shared `validate-processing-prerequisites` skill to ensure safe execution.

## When to Use  
When the target is explicitly `output:calibrate_bench` and prerequisite validation is required before executing the `calibrate_bench` tool.

## Inputs / Expected Context  
- Target processing step: `calibrate_bench`  
- Current `available_outputs` (from `inspect`)  
- Starting stock status (whether prior processing has been performed)  
- [reuse skill: validate-processing-prerequisites | when: before executing calibrate_bench | provides: ensuring prerequisites are met]  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing calibrate_bench | provides: ensuring prerequisites are met]  
2. Execute the `calibrate_bench` tool to produce `output:calibrate_bench`.  
3. Confirm the tool succeeded and the work order ends as required.  

## Verification  
- `output:calibrate_bench` is explicitly listed in `available_outputs` after inspection.  
- Prerequisite validation via `validate-processing-prerequisites` confirmed success before tool execution.  
- No redundant operations were executed (e.g., `activate_joint` or `shape_joint` were not run unnecessarily).  

## Constraints / Guardrails  
- Prerequisite validation via `validate-processing-prerequisites` must occur before `calibrate_bench` to avoid irreversible failures.  
- Do not assume dependencies between `calibrate_bench` and unrelated steps like `activate_joint` or `shape_joint`.  

## Output  
The `output:calibrate_bench` (calibrated fixture) produced by the `calibrate_bench` tool, with confirmed prerequisite validation via the shared `validate-processing-prerequisites` skill.
