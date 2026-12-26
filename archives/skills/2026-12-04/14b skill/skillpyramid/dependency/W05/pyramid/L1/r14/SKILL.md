---
name: dependency-w05-r14
description: |
  Ensure `shape_joint` prerequisite is validated before `assemble_unit`
---

# Shape-Joint Prerequisite for Assembly

## Purpose
Confirm `output:shape_joint` is available before executing `assemble_unit` to avoid irreversible errors

## When to Use
Before attempting `assemble_unit` when `output:shape_joint` is a known prerequisite (as indicated by prior `missing_processing_prerequisite` errors)

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Target operation: `assemble_unit`
- Acceptance rules for `assemble_unit`

## Workflow
1. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]
2. Execute `assemble_unit` only after validation confirms `output:shape_joint` is available

## Verification
- Confirm `output:shape_joint` is explicitly listed in `available_outputs` via validation
- Ensure no `missing_processing_prerequisite` errors occur during `assemble_unit`

## Constraints / Guardrails
- Cannot bypass validation; skipping guarantees failure
- Must execute before `assemble_unit` when `output:shape_joint` is required

## Output
- Confirmation that `output:shape_joint` is available for `assemble_unit`
