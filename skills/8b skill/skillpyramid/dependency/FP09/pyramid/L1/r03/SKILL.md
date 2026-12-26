---
name: dependency-fp09-r03
description: |
  Provisional Skill: **Floor Slabs Construction as a Required Step**
---

### Provisional Skill: **Floor Slabs Construction as a Required Step**

## Purpose
Ensure floor slabs are constructed as a mandatory component of the final model when not already present in starting stock.

## When to Use
When the target deliverable requires "room floors and walls" and `floor_slabs` are absent from starting_stock, but `wall_network` is available.

## Inputs / Expected Context
- `wall_network` from fragment calibration and assembly
- Absence of `floor_slabs` in starting_stock
- Optional presence of `assembled_plan` and `split_axes` from prior calibration steps

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall_network is absent | provides: calibrated wall network]
2. Execute `build_floor_slabs` to generate the required room floor slabs.

## Verification
Confirm presence of `floor_slabs` in inventory after execution.

## Constraints / Guardrails
- Requires `wall_network` as a prerequisite
- Cannot be applied to models with pre-existing `floor_slabs`
- Assumes `wall_network` is fully validated before floor slab construction

## Output
`floor_slabs` for integration into the complete model
