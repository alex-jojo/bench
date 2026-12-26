---
name: dependency-fp09-r17
description: |
  Produce walls_with_openings by first calibrating wall networks, then extruding walls into wall_solids and cutting openings.
---

### Provisional Skill:  
**"To produce `walls_with_openings`, first calibrate wall networks using `wall-network-calibration-and-construction`, then extrude walls into `wall_solids` and cut openings."**

## Purpose
Generate `walls_with_openings` by leveraging pre-built wall network infrastructure through calibration and geometric processing.

## When to Use
After wall network calibration and construction to ensure geometric consistency for opening creation.

## Inputs / Expected Context
- `wall_network` from fragment calibration and assembly
- Prior wall axes (`wall_axes`) for alignment

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall_network is needed | provides: wall_network]
2. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` from the network.
3. **Cut Openings**: Apply `cut_openings` to `wall_solids` to produce `walls_with_openings`.

## Verification
Confirm presence of `walls_with_openings` in inventory after execution.

## Constraints / Guardrails
- Requires valid wall network as prerequisite
- Cannot operate on non-networked wall data

## Output
`walls_with_openings` for subsequent floor slab and room boundary analysis
