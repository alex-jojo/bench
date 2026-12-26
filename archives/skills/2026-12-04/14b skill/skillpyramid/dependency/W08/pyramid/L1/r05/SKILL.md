---
name: dependency-w08-r05
description: |
  Provisional Skill: Assembly-Station Output Production with Calibration Reuse
---

# Assembly-Station Output Production with Calibration Reuse

## Purpose
Produce `output:assemble_unit` by executing a sequence of processing steps, with a delegated calibration operation as prerequisite.

## When to Use
When starting from unprocessed stock and targeting `output:assemble_unit`, with the requirement to calibrate the fixture before core formation.

## Inputs / Expected Context
- No prior processing outputs available
- Workpiece has sufficient work units for all operations
- [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] must be completed before core formation

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Run `treat_core` to produce `output:treat_core`
3. Run `form_core` to produce `output:form_core`
4. Run `activate_joint` to produce `output:activate_joint`
5. Run `shape_joint` to produce `output:shape_joint`
6. Run `assemble_unit` to produce `output:assemble_unit`

## Verification
- Confirm `output:calibrate_bench` is available via `inspect` before proceeding
- Verify intermediate outputs (`output:treat_core`, `output:form_core`, etc.) are available
- Confirm `output:assemble_unit` is generated via `inspect` or `finish_work_order`

## Constraints / Guardrails
- `calibrate-bench` must be completed before `form_core`
- Repeating `calibrate-bench` after completion will scrap the workpiece
- Sequence must follow exact order to avoid scrapping

## Output
- `output:assemble_unit` (assembly-station output)
