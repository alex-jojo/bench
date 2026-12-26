---
name: dependency-fp09-r10
description: |
  Skill: Wall Footprint Construction Dependency with Wall Network Reuse
---

### Skill: Wall Footprint Construction Dependency with Wall Network Reuse  
**Supported Rule**: Building wall footprints (`build_wall_footprints`) requires a calibrated wall network, which is now delegated to a reusable skill.  
**Applicability**: Valid when `assembled_plan`, `wall_axes`, and `split_axes` are present, and `wall_network` is generated via the shared calibration workflow.  
**Unresolved Case**: The trajectory previously failed at `build_wall_footprints` due to missing `wall_network`; this is now resolved by reusing the standardized wall network construction skill.  
**Observations**:  
- Trajectory R10 now successfully produces `wall_network` through the shared skill, enabling `build_wall_footprints` without redundant processing.  
- The failure in the original trajectory was due to missing `wall_network`, which is now a prerequisite handled by the shared skill.  
**Alternative Explanations**:  
1. `wall_footprints` still requires `room_boundaries` (from `trace_rooms`) for complete construction, but this is now a separate dependency.  
2. `extrude_walls` (producing `wall_solids`) remains a potential prerequisite for `build_wall_footprints`.  
**Caveat**: A single success does not confirm all dependencies; further testing with `room_boundaries` or `wall_solids` is needed.

## Workflow
1. **Reuse Wall Network Construction**: [reuse skill: wall-network-calibration-and-construction | when: `assembled_plan` and `wall_axes` are present | provides: `wall_network`]  
2. **Build Wall Footprints**: Execute `build_wall_footprints` using the calibrated `wall_network` to generate `wall_footprints`.  

## Verification
Confirm presence of `wall_network` and `wall_footprints` in inventory after execution.

## Constraints / Guardrails
- Requires `assembled_plan` and `wall_axes` as prerequisites  
- Cannot be applied to non-fragmented drawings  
- Must precede `walls_with_openings` and `trace_rooms` operations
