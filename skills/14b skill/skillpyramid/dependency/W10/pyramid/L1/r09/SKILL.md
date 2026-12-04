---
name: dependency-w10-r09
description: |
  Product Assembly and Delivery Workflow with Reused Prerequisites
---

# Product Assembly and Delivery Workflow with Reused Prerequisites

## Purpose
Execute a validated sequence of core formation, assembly, and delivery steps while reusing foundational prerequisites.

## When to Use
When assembling and delivering a product that requires `output:form_core` and `output:assemble_unit` as foundational steps, with subsequent joint shaping, bench calibration, tuning, packaging, and delivery.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- `output:activate_joint` and `output:treat_core` may be pre-present (optional)

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: core/assembly prerequisites needed | provides: form_core + assemble_unit]
2. Run `shape_joint` tool to produce `output:shape_joint`
3. Run `calibrate_bench` tool to produce `output:calibrate_bench`
4. Run `tune_unit` tool to produce `output:tune_unit`
5. Run `package_unit` tool to produce `output:package_unit`
6. Submit via `deliver` tool to complete delivery

## Verification
- Confirm presence of all required outputs: `form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`
- Ensure no work-unit exhaustion or irreversible failures occurred
- Verify `deliver` tool successfully submitted product

## Constraints / Guardrails
- Reused prerequisite must complete successfully before proceeding
- Sequence must follow dependency order (form_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit)
- Cannot skip steps or reorder independent operations without explicit testing
- Starting stock with `treat_core` does not bypass `form_core` execution

## Output
- Delivered product with all required outputs completed in validated sequence
