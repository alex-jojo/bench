---
name: resolve-door-positions-before-publication
description: |
  Skill: **Resolve Door Positions Before Publication** with prerequisite dependency enforcement
---

### Skill: **Resolve Door Positions Before Publication**  
**Supported Rules**:  
- **Prerequisite**: `validate-door-prerequisites` must be executed before `publish` to fulfill the work order's requirement for `door_positions`.  
- **Observation**: The trajectory's publication rejection (step 4) confirms that `door_positions` was absent from the inventory, directly linking the missing output to the failed submission.  

**Applicability**:  
- This rule applies to work orders requiring `door_positions` as a deliverable, provided the starting stock does not already include it.  
- Valid only when `resolve_door_positions` is the sole tool producing `door_positions` (as per the tool list).  

**Unresolved Cases**:  
- **Untested Possibility**: Could alternative workflows (e.g., deriving door positions from `wall_solids` or `split_axes`) bypass `resolve_door_positions`?  
- **Evidence Rules Out**: The tool list explicitly defines `resolve_door_positions` as the sole producer of `door_positions`, eliminating alternative generation paths in this instance.  

**Caveat**:  
- A single trajectory cannot confirm universal rules; other instances may vary based on starting stock or tool availability.  
- The sequence `weld_endpoints → build_wall_footprints → extrude_walls` is valid but insufficient without `resolve_door_positions` for publication.  

**Cited Trajectory**:  
- **ID**: R13 (FP06)  
- **Observation**: Step 4's publication rejection confirms `door_positions` was missing, validating the prerequisite.

## Workflow  
1. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan are required | provides: validated prerequisites]  
2. Proceed to `publish` with confirmed `door_positions` in inventory.  

## Verification  
Check that `door_positions` is produced only after the dependency skill confirms both `wall_solids` and `assembled_plan` are available.  

## Constraints / Guardrails  
- Fails if `validate-door-prerequisites` cannot validate prerequisites.  
- Cannot be used independently without the dependency skill.
