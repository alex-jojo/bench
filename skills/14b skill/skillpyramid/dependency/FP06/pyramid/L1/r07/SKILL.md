---
name: dependency-fp06-r07
description: |
  Floor Slab Construction Dependency with Wall Network Reuse
---

# Floor Slab Construction Dependency

## Purpose
Ensure floor slabs are generated after confirming connected wall network topology and wall footprints

## When to Use
When preparing to deliver `floor_slabs` for enclosed rooms, after wall network construction is complete

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)
- `wall_footprints` (from build_wall_footprints)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: wall geometry preparation | provides: connected wall network]
2. Execute `build_floor_slabs` operation after confirming:
   - `wall_network` (from wall-axis-network-construction)
   - `wall_footprints` (from build_wall_footprints)

## Verification
Confirm `floor_slabs` is present in inventory after execution

## Constraints / Guardrails
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- Cannot be repeated once completed (single-use processing)

## Output
`floor_slabs` (room floor slabs for enclosed spaces)
