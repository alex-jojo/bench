---
name: dependency-w04-r09
description: |
  Product Delivery Workflow with Core Processing Reuse
---

# Product Delivery Workflow with Core Processing Reuse

## Purpose
Execute a complete product delivery workflow by reusing core-processing for foundational outputs and sequencing downstream operations to meet delivery acceptance rules.

## When to Use
When delivering a product that requires sequential processing steps starting with core preparation, followed by joint activation, assembly, calibration, tuning, and packaging.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- [reuse skill: core-processing | when: core prerequisites needed | provides: `output:form_core`, `output:treat_core`]

## Workflow
1. [reuse skill: core-processing | when: core prerequisites needed | provides: `output:form_core`, `output:treat_core`]
2. Execute `activate_joint` to produce `output:activate_joint`
3. Execute `shape_joint` to produce `output:shape_joint`
4. Execute `assemble_unit` to produce `output:assemble_unit`
5. Execute `calibrate_bench` to produce `output:calibrate_bench`
6. Execute `tune_unit` to produce `output:tune_unit`
7. Execute `package_unit` to produce `output:package_unit`

## Verification
- Confirm all outputs listed in `available_outputs` after `package_unit` (including `output:package_unit`) are present
- Ensure `output:form_core` and `output:treat_core` are available from core-processing
- Verify no repeated processing attempts (would scrap workpiece)

## Constraints / Guardrails
- Repeating any step after success will permanently scrap the workpiece
- Core-processing must be completed before downstream operations
- Operations must be executed in sequence (core-processing first, then joint activation, assembly, etc.)

## Output
- All outputs required for delivery acceptance: `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`, `output:form_core`, `output:treat_core`
