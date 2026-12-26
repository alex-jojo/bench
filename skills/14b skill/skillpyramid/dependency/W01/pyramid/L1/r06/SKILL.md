---
name: dependency-w01-r06
description: |
  Provisional Skill: Direct Calibration for Fixture Output
---

# Direct Calibration for Fixture Output

## Purpose
Delegate to the shared direct-tool-execution pattern for producing the calibrated fixture output

## When to Use
When the target is explicitly `output:calibrate_bench` and no prerequisites are required

## Inputs / Expected Context
- Empty starting_stock for `output:calibrate_bench`
- No prior processing steps required
- Target output explicitly matches `output:calibrate_bench`

## Workflow
[reuse skill: direct-tool-execution | when: target is output:calibrate_bench | provides: direct tool execution for fixture output]

## Verification
- Output is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Only applicable for tools that produce single outputs without dependencies
- Cannot be used for operations requiring intermediate steps or prerequisites
- Repeating the operation scrapps the workpiece

## Output
The specific output produced by the executed tool (output:calibrate_bench)
