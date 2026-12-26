---
name: direct-tool-execution
description: |
  Execute a single tool to produce its output directly without prerequisites
---

# Direct Tool Execution for Core/Joint/Fixture Outputs

## Purpose
Provide a foundational atomic operation for tools that generate core, joint, or fixture outputs directly without requiring prior processing steps

## When to Use
When the target output is explicitly the result of a single tool execution (e.g., output:treat_core, output:activate_joint, output:calibrate_bench) and no prerequisites are required

## Inputs / Expected Context
- Empty starting_stock for the specific tool's output
- No prior processing steps required
- Target output explicitly matches the tool's produced output

## Workflow
1. Execute the required tool (treat_core, activate_joint, or calibrate_bench) directly
2. Confirm output availability via inspection
3. Submit via finish_work_order when the target output is achieved

## Verification
- Output is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Only applicable for tools that produce single outputs without dependencies
- Cannot be used for operations requiring intermediate steps or prerequisites
- Repeating the operation scrapps the workpiece

## Output
The specific output produced by the executed tool (e.g., output:treat_core, output:activate_joint, output:calibrate_bench)

[reuse skill: direct-tool-execution | when: single-output tool execution | provides: direct output generation]
