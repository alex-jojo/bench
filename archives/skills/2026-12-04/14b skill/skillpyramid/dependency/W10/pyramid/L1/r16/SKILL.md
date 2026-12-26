---
name: dependency-w10-r16
description: |
  Provisional Skill: Tuning-Station Output Production with Reused Prerequisites
---

# Tuning-Station Output Production with Reused Prerequisites

## Purpose
Produce `output:tune_unit` by reusing foundational core/assembly prerequisites and executing subsequent processing steps.

## When to Use
When producing `output:tune_unit` after completing core formation and assembly, with explicit dependency on `package_unit` as a prerequisite.

## Inputs / Expected Context
- [reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly needed | provides: form_core, assemble_unit]
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- Prior execution of `shape_joint` and `package_unit` must be confirmed

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly needed | provides: form_core, assemble_unit]
2. Execute `shape_joint` tool to produce `output:shape_joint`
3. Execute `package_unit` tool to produce `output:package_unit`
4. Execute `tune_unit` tool to produce `output:tune_unit`

## Verification
- Confirm `output:form_core` and `output:assemble_unit` are available from the reused prerequisite
- Confirm `output:shape_joint` and `output:package_unit` are present in `available_outputs`
- Ensure `output:tune_unit` is successfully generated without work-unit exhaustion

## Constraints / Guardrails
- Core prerequisites must be completed before proceeding to shape or package steps
- `package_unit` is a mandatory prerequisite for `tune_unit`
- Cannot proceed to `tune_unit` if any prior step fails or outputs are missing

## Output
- `output:tune_unit` (tuning-station output)
