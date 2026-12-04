---
name: dependency-w10-r15
description: |
  Calibrate Fixture Output Dependency with Reused Core Formation
---

# Calibrate Fixture Output Dependency with Reused Core Formation

## Purpose
Provide the `output:calibrate_bench` (calibrated fixture) output while ensuring foundational core and assembly prerequisites are met via reuse.

## When to Use
When `output:calibrate_bench` is required, and foundational core and assembly outputs (`output:form_core`, `output:assemble_unit`) are needed as prerequisites.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: core and assembly prerequisites needed | provides: form_core and assemble_unit]
2. Run `treat_core` tool to produce `output:treat_core`
3. Run `calibrate_bench` tool to produce `output:calibrate_bench`

## Verification
- Confirm `output:form_core`, `output:assemble_unit`, and `output:treat_core` are present in `available_outputs` after step 1 and 2
- Ensure `output:calibrate_bench` is successfully produced in step 3
- Ensure no work-unit exhaustion or irreversible failures occurred during processing

## Constraints / Guardrails
- The reuse reference must be executed before `treat_core` and `calibrate_bench`
- Cannot skip or reorder steps 1-3 within this atomic capability
- Only applicable when these outputs are explicitly required by downstream workflows

## Output
- `output:calibrate_bench` (calibrated fixture)
