---
name: core-processing
description: |
  Form and treat the core to produce foundational outputs for downstream operations.
---

# Core-Processing Atomic Capability

## Purpose
Provide reusable core-forming and treatment operations that generate `output:form_core` and `output:treat_core` as prerequisites for joint activation, assembly, and product acceptance.

## When to Use
When the work order requires foundational core outputs that are prerequisites for joint activation, assembly, or product acceptance rules.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`

## Workflow
[reuse skill: core-processing | when: foundational core processing required | provides: output:form_core and output:treat_core]
1. Execute `form_core` to produce `output:form_core`
2. Execute `treat_core` to produce `output:treat_core`

## Verification
- Confirm both `output:form_core` and `output:treat_core` are present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)

## Constraints / Guardrails
- Repeating `form_core` or `treat_core` after success will permanently scrap the workpiece
- These operations must be executed in sequence (form first, then treat)
- Cannot be used as standalone product outputs; only as prerequisites

## Output
- `output:form_core`
- `output:treat_core`
