---
name: dependency-fp11-r10
description: |
  Provisional Skill: Sequential Wall and Door Processing for Complete Model
---

### Provisional Skill: Sequential Wall and Door Processing for Complete Model  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` (wall solids must precede door positioning).  
   - **Observation:** Trajectory R10 completes `build_wall_footprints` (step 1) and `extrude_walls` (step 2) before resolving door positions (step 3). This establishes that wall footprints must be extruded into solids to define the geometry for door openings.  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` → `cut_openings` (door placements require wall solids as input).  
   - **Observation:** Step 3 (`resolve_door_positions`) produces `door_positions`, which is consumed by step 4 (`cut_openings`) to generate `walls_with_openings`. This confirms door openings depend on pre-existing wall solids.  

3. **Final Publication Condition:**  
   - `publish` requires `walls_with_openings` and `floor_slabs` (from starting_stock).  
   - **Observation:** Trajectory R10 successfully publishes after `cut_openings` (step 5), validating that all required outputs (`walls_with_openings`, `floor_slabs`, and `assembled_plan`) are present.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be applied to wall footprints (not solids)? The evidence rules this out, as `cut_openings` fails without `wall_solids` (step 4’s output).  
- **Missing Inputs:** If `wall_solids` were absent, `resolve_door_positions` would be invalid. This trajectory assumes `extrude_walls` is always required before door processing.  

**Applicability:** This skill applies to work orders with starting_stock including `assembled_plan`, `wall_network`, and `floor_slabs`, and requiring `complete_model` as the target.  

**Caveat:** A single trajectory cannot confirm this sequence works universally. For example, if wall footprints are already solids (e.g., from prior steps), `extrude_walls` might be redundant. However, in this case, the observed success validates the sequence.
