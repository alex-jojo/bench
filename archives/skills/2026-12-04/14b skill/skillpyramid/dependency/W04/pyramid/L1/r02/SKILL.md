---
name: dependency-w04-r02
description: |
  Generate required output by reusing core-processing for foundational form_core
---

# Direct Output Generation via Core-Forming with Reuse

## Purpose
Delegate core-forming operations to the shared core-processing skill to produce required `output:form_core` when not present in starting stock

## When to Use
When the target output `output:form_core` is explicitly named in the work order but not pre-present in starting stock

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core`

## Workflow
1. [reuse skill: core-processing | when: output:form_core not present | provides: output:form_core]

## Verification
- Confirm `output:form_core` is present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)

## Constraints / Guardrails
- Repeating core-processing after success will permanently scrap the workpiece
- Must verify `output:form_core` availability before submission
- Cannot assume `output:treat_core` availability despite core-processing producing it

## Output
- `output:form_core`
