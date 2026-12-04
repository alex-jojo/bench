---
name: dependency-w08-r03
description: |
  Provisional Skill: Activate Joint for Target Output with Calibration Reuse
---

# Activate Joint for Target Output

## Purpose
Execute the `activate_joint` tool to produce the `output:activate_joint` target, with optional calibration dependency when required.

## When to Use
When the workpiece starts with no prior processing and the target is solely `output:activate_joint`, or when calibration is required as a prerequisite for activation.

## Inputs / Expected Context
- No prior processing steps (can be executed independently).
- Workpiece must have sufficient work units to complete activation.
- Optional: `output:calibrate_bench` if calibration is required before activation.

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Run the `activate_joint` tool.
3. Confirm the output `output:activate_joint` is generated via inspection.

## Verification
- The `inspect` tool confirms `output:activate_joint` is available in `available_outputs`.
- If calibration was required, `output:calibrate_bench` must be present in `available_outputs` before activation.

## Constraints / Guardrails
- Repeating `activate_joint` after completion will scrap the workpiece.
- Calibration must be completed before activation if required by the workflow.
- Calibration is not required in the base case where no prior processing is needed.

## Output
- `output:activate_joint` (the activated joint output).
