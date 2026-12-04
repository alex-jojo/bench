---
name: dependency-w10-r17
description: |
  Provisional Skill: Packaging-Station Output Prerequisites with Reused Core Assembly
---

# Packaging-Station Output Prerequisites with Reused Core Assembly

## Purpose
Verify and satisfy prerequisites for `package_unit` execution, leveraging a shared atomic capability for core formation and assembly.

## When to Use
When preparing to execute `package_unit` and ensuring foundational core and assembly outputs are available through a reusable atomic skill.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order
- `package_unit` tool is explicitly required in the workflow

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: core and assembly outputs required | provides: form_core and assemble_unit]
2. Execute `activate_joint` tool to produce `output:activate_joint`
3. Execute `shape_joint` tool to produce `output:shape_joint`
4. Execute `calibrate_bench` tool to produce `output:calibrate_bench`
5. Attempt `package_unit` execution, verifying all prerequisites are satisfied

## Verification
- Confirm `output:form_core` and `output:assemble_unit` are present from the reused skill
- Ensure `output:activate_joint`, `output:shape_joint`, and `output:calibrate_bench` are available
- Validate `package_unit` eligibility through execution attempt or inspection

## Constraints / Guardrails
- The shared core-formation-and-assembly-prerequisites must be executed first
- Cannot skip or reorder foundational steps within this workflow
- Only applicable when `package_unit` is explicitly required in the workflow

## Output
- `output:form_core` (formed core)
- `output:assemble_unit` (assembly-station output)
- `output:activate_joint` (activated joint)
- `output:shape_joint` (shaped joint)
- `output:calibrate_bench` (calibrated fixture)
