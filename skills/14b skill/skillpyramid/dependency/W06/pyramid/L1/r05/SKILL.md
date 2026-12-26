---
name: dependency-w06-r05
description: |
  Assembly-Station Output Production with Reused Core Formation
---

# Assembly-Station Output Production with Reused Core Formation

## Purpose
Produce `output:assemble_unit` by executing assembly station operations with a reused core-formation capability.

## When to Use
When `output:assemble_unit` is required and `output:form_core` is not present in starting_stock.

## Inputs / Expected Context
- Starting stock with no prior `output:form_core`
- `output:activate_joint` already present
- Sufficient work units (3 units consumed: treat_core, shape_joint, assemble_unit)

## Workflow
1. Execute the `treat_core` tool at the core-treatment station.
2. Execute the `shape_joint` tool at the joint-shaping station.
3. [reuse skill: form-core-output | when: output:form_core needed | provides: formed core]
4. Execute the `assemble_unit` tool at the assembly station.

## Verification
Check `available_outputs` after processing to confirm `output:assemble_unit` is present and `output:form_core` was generated via reuse.

## Constraints / Guardrails
- Single-use operation: Repeating any completed operation (including reused form-core-output) will scrap the workpiece.
- Requires no prerequisites beyond the initial stock state for `output:form_core`.

## Output
`output:assemble_unit` produced by the assembly station with reused `output:form_core`
