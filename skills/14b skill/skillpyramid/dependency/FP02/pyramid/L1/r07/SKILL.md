---
name: dependency-fp02-r07
description: |
  Provisional Skill: Resolve Door Positions After Wall Footprints with Integrated Wall-Opening Fabrication
---

### Provisional Skill: Resolve Door Positions After Wall Footprints with Integrated Wall-Opening Fabrication

**Supported Rules:**  
- To deliver `walls_with_openings`, **extrude-walls-cut-openings-sequence** must be executed after `wall_network` and `door_positions` are available.  
- The sequence `split_intersections → weld_endpoints → build_wall_footprints → [reuse extrude-walls-cut-openings-sequence]` is required to generate the required output.  
- **Publication** is only valid when `walls_with_openings` is confirmed in the inventory.  

**Applicability:**  
- This rule applies to tasks requiring wall solids with openings derived from wall footprints and door positions.  
- Observed in trajectory **R07**: Prior failure to publish without `door_positions` is now resolved through integration with the shared sequence.  

**Unresolved Cases:**  
- No evidence confirms whether `extrude-walls-cut-openings-sequence` depends on other outputs beyond `wall_network` and `door_positions`.  
- Alternative paths (e.g., reordering `split_intersections` or `weld_endpoints`) remain untested.  

**Cited Evidence:**  
- Trajectory R07: `door_positions` was missing in available_outputs after step 3, causing publication rejection.  
- The new shared sequence ensures `walls_with_openings` is generated through atomic reuse, resolving prior dependency gaps.  

## Workflow
1. [reuse skill: split-intersections | when: wall_axes available | provides: split_axes]  
2. [reuse skill: weld-endpoints | when: split_axes available | provides: wall_network]  
3. [reuse skill: build-wall-footprints | when: wall_network available | provides: wall_footprints]  
4. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]  

## Verification
Confirm `walls_with_openings` is in the inventory after executing all four steps in sequence.  

## Constraints / Guardrails
- Must execute `split_intersections` → `weld_endpoints` → `build_wall_footprints` before reusing the shared sequence.  
- Cannot reuse `walls_with_openings` from prior processing (single-use constraint).  
- Requires sufficient work units to complete all operations.  
- Cannot be applied if `wall_network` or `door_positions` are missing.  

## Output
walls_with_openings (wall solids with scheduled openings cut)
