---
name: dependency-w04-r14
description: |
  Assemble Unit Prerequisite with Core Processing Delegation
---

# Assemble Unit Prerequisite with Core Processing Delegation

## Purpose
Ensure prerequisite shape_joint output is available before executing assemble_unit, with core-processing delegation for foundational outputs.

## When to Use
When preparing to execute assemble_unit and requiring foundational core outputs (form_core, treat_core) as prerequisites for downstream operations.

## Inputs / Expected Context
- Starting stock with raw core material
- No pre-existing `output:form_core` or `output:treat_core`
- No prior `output:shape_joint`

## Workflow
1. [reuse skill: core-processing | when: core preparation needed | provides: form_core, treat_core]
2. Execute `shape_joint` to produce `output:shape_joint`
3. Execute `assemble_unit` to produce `output:assemble_unit`

## Verification
- Confirm `output:form_core` and `output:treat_core` are present from core-processing
- Confirm `output:shape_joint` is generated before assemble_unit
- Ensure `output:assemble_unit` is successfully produced

## Constraints / Guardrails
- Core-processing must be completed before shape_joint
- Repeating core-processing steps after success will scrap the workpiece
- Assemble_unit requires shape_joint as explicit prerequisite

## Output
- `output:assemble_unit`
