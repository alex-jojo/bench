---
name: dependency-fp02-r15
description: |
  Ensure floor_slabs via build_floor_slabs after wall-opening generation
---

# Floor Slab Dependency with Reuse

## Purpose  
Generate `floor_slabs` by reusing wall-opening fabrication and ensuring it precedes submission.  

## When to Use  
When `floor_slabs` is required for deliverables, after wall-opening generation (`walls_with_openings`) but before submission.  

## Inputs / Expected Context  
- `walls_with_openings` (produced by `generate-walls-with-openings`)  
- `wall_network` (from wall footprint assembly)  
- `split_axes` (from wall axis extraction)  

## Workflow  
1. [reuse skill: generate-walls-with-openings | when: wall_solids and door_positions available | provides: walls_with_openings]  
2. Execute `build_floor_slabs` using `walls_with_openings` and contextual wall data to produce `floor_slabs`.  

## Verification  
Confirm `floor_slabs` is in the inventory before submission.  

## Constraints / Guardrails  
- `generate-walls-with-openings` must complete before invoking `build_floor_slabs`.  
- Reusing `generate-walls-with-openings` ensures consistent wall-opening generation across workflows.  
- `build_floor_slabs` depends on `walls_with_openings` and cannot proceed without it.  

## Output  
`floor_slabs` (room floor slabs required for deliverables).
