---
name: form-core-output
description: |
  Run the core-forming station to produce the required formed core output.
---

# Form Core Output Production

## Purpose
Produce the `output:form_core` by executing the core-forming station as a standalone atomic operation.

## When to Use
When the target requires `output:form_core` and it is not present in the initial `starting_stock`.

## Inputs / Expected Context
- Starting stock with no prior `output:form_core`
- Sufficient work units (1 unit consumed)

## Workflow
[reuse skill: form-core-output | when: producing `output:form_core` | provides: `output:form_core`]

## Verification
Check `available_outputs` after processing to confirm `output:form_core` is present.

## Constraints / Guardrails
- Single-use operation: Repeating `form_core` after completion will scrap the workpiece.
- Requires no prerequisites beyond the initial stock state.

## Output
`output:form_core` produced by the core-forming station.
