---
name: dependency-w01-r05
description: |
  Provisional Skill: Product-Luma Assembly Sequence with Reuse
---

# Product-Luma Assembly Sequence with Reuse

## Purpose
Assemble a qualified `product-luma` by executing required tools in sequence, reusing atomic operations for core/joint outputs

## When to Use
When assembling `product-luma` and needing to execute core/joint outputs that can be directly produced via atomic operations

## Inputs / Expected Context
- Starting_stock containing `treat_core` (already present)
- Empty starting_stock for `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit`
- Target output explicitly matching `product-luma`

## Workflow
1. Execute `form_core` directly (requires `treat_core` from starting_stock)
2. [reuse skill: direct-tool-execution | when: activate_joint needed | provides: output:activate_joint]
3. [reuse skill: direct-tool-execution | when: shape_joint needed | provides: output:shape_joint]
4. Execute `assemble_unit` after confirming prerequisites are met
5. Submit via `finish_work_order` when all required outputs are available

## Verification
- `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit` outputs are available in available_outputs
- No missing_processing_prerequisite errors during execution
- `product-luma` acceptance rule is satisfied

## Constraints / Guardrails
- `form_core` requires `treat_core` from starting_stock
- Reuse references for `activate_joint` and `shape_joint` must be executed in sequence
- Repeating operations scrapps the workpiece

## Output
A qualified `product-luma` meeting all acceptance criteria with validated prerequisites
