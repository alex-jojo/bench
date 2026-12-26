---
name: dependency-w04-r16
description: |
  Packaging-Station Output Dependency with Core-Processing Reuse
---

# Packaging-Station Output Dependency with Core-Processing Reuse

## Purpose
Ensure packaging-unit execution by verifying prerequisites including core-processing outputs and assembly-unit completion.

## When to Use
When preparing to execute `package_unit` and needing to confirm all prerequisites are met, including core-processing outputs and intermediate assembly steps.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:assemble_unit`
- [reuse skill: core-processing | when: core prerequisites needed | provides: output:form_core and output:treat_core]

## Workflow
1. [reuse skill: core-processing | when: core prerequisites needed | provides: output:form_core and output:treat_core]
2. Execute `assemble_unit` to produce `output:assemble_unit` (required prerequisite for `package_unit`)
3. Attempt `package_unit` only after verifying all prerequisites are met

## Verification
- Confirm `output:form_core` and `output:treat_core` are present via core-processing reuse
- Ensure `output:assemble_unit` is present in available_outputs
- Validate no repeated processing attempts (would scrap workpiece)

## Constraints / Guardrails
- Repeating core-processing after success will permanently scrap the workpiece
- Core-processing must be executed before `assemble_unit`
- Cannot be used as standalone product outputs; only as prerequisites
- `package_unit` requires explicit verification of all prerequisites beyond core-processing outputs

## Output
- `output:package_unit` (if all prerequisites are successfully completed)
