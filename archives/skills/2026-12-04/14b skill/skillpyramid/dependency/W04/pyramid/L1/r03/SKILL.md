---
name: dependency-w04-r03
description: |
  Activated Joint Production Sequence with Core Reuse
---

# Activated Joint Production Sequence with Core Reuse

## Purpose
Produce `output:activate_joint` by reusing foundational core-processing outputs and executing joint activation.

## When to Use
When the work order requires `output:activate_joint` and depends on core-processing outputs as prerequisites.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`

## Workflow
1. [reuse skill: core-processing | when: core processing required | provides: output:form_core, output:treat_core]
2. Execute `activate_joint` to produce `output:activate_joint`

## Verification
- Confirm `output:form_core` and `output:treat_core` are present from core-processing
- Confirm `output:activate_joint` is present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)

## Constraints / Guardrails
- Core-processing must complete successfully before activating the joint
- Reusing core-processing is mandatory; local reimplementations are disallowed
- Cannot be used as standalone product outputs; only as prerequisites

## Output
- `output:activate_joint`
