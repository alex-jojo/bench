---
name: dependency-w04-r10
description: |
  Product Assembly and Delivery Workflow with Core Processing Delegation
---

# Product Assembly and Delivery Workflow with Core Processing Delegation

## Purpose
Execute product assembly and delivery sequence while reusing core-processing for foundational outputs.

## When to Use
When assembling a product requiring joint activation, unit assembly, and delivery after core processing is complete.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- Pre-existing `output:calibrate_bench` and `output:tune_unit` from prior steps
- No pre-existing `output:form_core` or `output:treat_core`

## Workflow
1. [reuse skill: core-processing | when: need form_core and treat_core | provides: form_core and treat_core]
2. Execute `activate_joint` → Produces `output:activate_joint` (required for joint functionality)
3. Execute `shape_joint` → Produces `output:shape_joint` (dependent on activated joint)
4. Execute `assemble_unit` → Produces `output:assemble_unit` (requires shaped joint and pre-existing core/tune outputs)
5. Execute `package_unit` → Produces `output:package_unit` (requires assembled unit and pre-existing fixture/core/tune outputs)
6. Submit via `deliver` → Final product delivery after all acceptance criteria are met

## Verification
- Confirm `output:form_core` and `output:treat_core` are present from core-processing
- Ensure `output:activate_joint`, `output:shape_joint`, and `output:assemble_unit` are successfully generated
- Validate `output:package_unit` is produced before delivery submission

## Constraints / Guardrails
- Core-processing must be completed before any downstream operations
- Repeating core-processing steps will permanently scrap the workpiece
- All operations must follow strict dependency order (form → treat → activate → shape → assemble → package → deliver)

## Output
- Final delivered product with all acceptance criteria satisfied
