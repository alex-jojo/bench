---
name: dependency-w08-r13
description: |
  Assembly-Station Output Production with Calibrated Fixture Prerequisite
---

# Assembly-Station Output Production with Calibrated Fixture Prerequisite

## Purpose
Produce `output:assemble_unit` by ensuring all prerequisites (including `form_core`, which depends on `[reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]`) are completed in the correct order.

## When to Use
When assembling a unit that requires `output:assemble_unit`, ensuring that all dependent operations (including `form_core`, `treat_core`, `shape_joint`, and `activate_joint`) are completed, with `calibrate_bench` executed as a prerequisite for `form_core`.

## Inputs / Expected Context
- `[reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]`
- `output:form_core`
- `output:treat_core`
- `output:shape_joint`
- `output:activate_joint`
- Sufficient work units to execute all required operations.

## Workflow
1. Execute `[reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]` to ensure `output:calibrate_bench` is available.
2. Use `output:calibrate_bench` to execute `form_core`, producing `output:form_core`.
3. Ensure `output:treat_core`, `output:shape_joint`, and `output:activate_joint` are completed.
4. Run `assemble_unit` after all prerequisites are confirmed via `inspect`.

## Verification
- The `inspect` tool confirms `output:calibrate_bench`, `output:form_core`, `output:treat_core`, `output:shape_joint`, and `output:activate_joint` are available in `available_outputs`.
- No errors or missing prerequisites are reported during calibration or assembly.

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion will scrap the workpiece.
- Calibration must be completed before `form_core`, and `form_core` must be completed before `assemble_unit`.
- Ensure all prerequisites are verified via `inspect` before executing `assemble_unit`.

## Output
- `output:assemble_unit` (the assembly-station output).
