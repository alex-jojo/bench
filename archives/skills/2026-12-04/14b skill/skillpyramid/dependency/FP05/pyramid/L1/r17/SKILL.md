---
name: dependency-fp05-r17
description: |
  Provisional Skill: **Extrude Walls Before Cutting Openings** using shared wall-network-preparation
---

### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rule:**  
To produce `walls_with_openings`, the `extrude_walls` operation (producing `wall_solids`) must precede `cut_openings`. This is inferred from the failed submission in trajectory **R17**, where `publish` was attempted without `walls_with_openings` in the inventory. The available outputs after step 7 included `wall_footprints` but not `wall_solids` or `walls_with_openings`, indicating that `extrude_walls` and `cut_openings` were unexecuted.

**Applicability:**  
This rule applies when the target deliverable is `walls_with_openings`. The sequence `[reuse skill: wall-network-preparation | when: assembling wall geometry | provides: wall_network]` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate the final output. The trajectory confirms that omitting `extrude_walls` and `cut_openings` blocks submission.

**Unresolved Cases:**  
- Whether `resolve_door_positions` (producing `door_positions`) is strictly required before `cut_openings` remains untested in this instance.  
- The evidence rules out direct generation of `walls_with_openings` from `wall_footprints` alone.  

**Alternative Explanations Preserved:**  
Other dependencies (e.g., calibration steps) might indirectly affect `cut_openings`, but the trajectory does not confirm or refute this.

## Workflow
1. [reuse skill: wall-network-preparation | when: assembling wall geometry | provides: wall_network]
2. Build wall footprints using `build_wall_footprints`
3. Generate full-height wall solids with `extrude_walls`
4. Locate door positions in model coordinates via `resolve_door_positions`
5. Cut scheduled openings in wall solids using `cut_openings`

## Verification
Confirm `walls_with_openings` is present in available_outputs after execution
