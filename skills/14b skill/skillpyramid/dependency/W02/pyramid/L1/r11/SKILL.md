---
name: dependency-w02-r11
description: |
  Form Core with Prerequisite Validation
---

# Form Core with Prerequisite Validation

## Purpose
Execute `form_core` only after validating that `treat_core` is available in `available_outputs` using shared prerequisite validation logic

## When to Use
Before executing `form_core` when the workpiece has not yet been processed for `treat_core`

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Knowledge that `form_core` requires `treat_core` as input
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. Execute `form_core` to produce `output:form_core`
3. Consume 1 work unit and 1 call

## Verification
Confirm `validate-prerequisites` successfully verified `treat_core` availability before `form_core` execution. Use `inspect` to verify output availability post-validation.

## Constraints / Guardrails
- Cannot be used for tools with no declared inputs
- Must be executed before `form_core` to prevent irreversible failure
- Repeating validation after failure will not recover the workpiece

## Output
Confirmation that `treat_core` prerequisite was validated and `form_core` executed safely without scrapping the workpiece
