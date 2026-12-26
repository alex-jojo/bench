---
name: dependency-w06-r11
description: |
  Ensure form-core-output prerequisite for downstream operations
---

# Form Core Dependency with Reuse

## Purpose
Ensure `output:form_core` is available for downstream operations by reusing the atomic `form-core-output` skill.

## When to Use
When `output:form_core` is required but not present in starting_stock, and prior steps may have missed prerequisites.

## Inputs / Expected Context
- Starting stock with no prior `output:form_core`
- Sufficient work units (1 unit consumed via `form-core-output`)

## Workflow
1. [reuse skill: form-core-output | when: missing `output:form_core` | provides: `output:form_core`]
2. Confirm `output:form_core` is available via inspection.

## Verification
Check `available_outputs` after processing to confirm `output:form_core` is present.

## Constraints / Guardrails
- Single-use operation: Repeating `form-core-output` after completion will scrap the workpiece.
- Requires no prerequisites beyond the initial stock state (handled by `form-core-output`).

## Output
`output:form_core` produced by the `form-core-output` skill.
