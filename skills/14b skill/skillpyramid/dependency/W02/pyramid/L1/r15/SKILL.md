---
name: dependency-w02-r15
description: |
  Calibration Prerequisite for Assembly (delegates validation)
---

# Calibration Prerequisite for Assembly

## Purpose
Ensure fixture calibration (`calibrate_bench`) is validated as a prerequisite before executing `assemble_unit`, delegating validation to shared logic.

## When to Use
Before attempting `assemble_unit` when `output:calibrate_bench` is not in `starting_stock` or has not been explicitly completed in the trajectory.

## Inputs / Expected Context
- Current `available_outputs` from inspection
- `calibrate_bench` tool's output requirement for `assemble_unit`
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
   - Validate that `output:calibrate_bench` is present in `available_outputs` before executing `assemble_unit`
2. If validation confirms `output:calibrate_bench` is available:
   - Proceed with `assemble_unit` execution
   - Consume 1 work unit and 1 call
3. If validation fails:
   - Fail the operation with "missing_processing_prerequisite" error
   - Prevent `assemble_unit` execution to avoid scrapping the workpiece

## Verification
Confirm `validate-prerequisites` correctly identifies `output:calibrate_bench` as a required input for `assemble_unit` through inspection of `available_outputs`.

## Constraints / Guardrails
- Cannot be used if `calibrate_bench` is not explicitly required by `assemble_unit`
- Must be executed before `assemble_unit` regardless of other intermediate outputs
- Repeating validation after failure will not recover the workpiece

## Output
Confirmation that `output:calibrate_bench` is validated as a prerequisite for `assemble_unit`, enabling safe execution
