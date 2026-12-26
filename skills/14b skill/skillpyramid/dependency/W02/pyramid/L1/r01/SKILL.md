---
name: dependency-w02-r01
description: |
  Direct Core Treatment with Prerequisite Validation
---

# Direct Core Treatment with Prerequisite Validation

## Purpose
Apply `treat_core` tool directly to unprocessed starting stock after validating prerequisites to produce `output:treat_core`.

## When to Use
When the target is `output:treat_core` and the starting stock is unprocessed (no prior steps like `form_core` or `assemble_unit`), with prerequisite validation required before tool execution.

## Inputs / Expected Context
- Unprocessed starting stock (no prior outputs)
- Target explicitly requires `output:treat_core`
- [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation] must be executed first

## Workflow
1. Execute [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation] to confirm `treat_core` requirements are met
2. Apply `treat_core` tool directly to starting stock (no prior processing steps)
3. Confirm `output:treat_core` is available and submit via `finish_work_order`

## Verification
- `inspect` confirms `output:treat_core` is available after `treat_core` execution
- `finish_work_order` submission succeeds without errors

## Constraints / Guardrails
- Repeating `treat_core` after submission will scrap the workpiece
- Assumes starting stock contains no pre-formed core (untested alternative workflows like `form_core` → `treat_core` remain possible)

## Output
`output:treat_core` produced directly from unprocessed starting stock after validation
