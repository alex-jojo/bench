---
name: dependency-fp10-r05
description: |
  Provisional Skill: Wall Model Assembly Workflow with Shared Preparation
---

### Provisional Skill: Wall Model Assembly Workflow with Shared Preparation

**Supported Rule**:  
To deliver `walls_with_openings`, execute **[reuse skill: wall-network-and-door-position-preparation | when: wall network + door positions required | provides: wall_network + door_positions]** → `build_wall_footprints` → `extrude_walls` → `cut_openings` in sequence. This chain is required when starting stock includes `door_positions` (for scheduling openings) and prerequisites like `wall_network`/`split_axes` (for footprint derivation).  

**Applicability**:  
- Confirmed by trajectory **R05**, where these steps completed the target output with 3 calls (excluding submission).  
- `build_wall_footprints` depends on implicit wall network data (`wall_network` in starting_stock).  
- `cut_openings` requires `door_positions` (present in starting_stock) to locate openings.  

**Unresolved Cases**:  
- **Untested**: Whether `extrude_walls` could bypass `build_wall_footprints` if `wall_solids` were pre-existing.  
- **Ruled Out**: Reordering steps (e.g., `cut_openings` before `extrude_walls`) would fail due to missing `wall_solids` input.  

**Observations**:  
- Starting_stock already included `wall_network` and `split_axes`, enabling `build_wall_footprints`.  
- `metric_mosaic`/`assembled_plan` were unused in this path, suggesting they are optional for this target.  

**Alternative Explanations**:  
- If `door_positions` were absent, `resolve_door_positions` might precede `cut_openings`.  
- Calibration steps (`calibrate_*`) were unnecessary here, but their omission is untested.  

This rule applies to instances where wall footprints must be generated from a network and openings scheduled via pre-existing positions.
