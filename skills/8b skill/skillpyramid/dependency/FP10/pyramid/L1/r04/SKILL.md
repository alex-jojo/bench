---
name: dependency-fp10-r04
description: |
  Ensures floor slabs are constructed before model submission, with reuse of wall extrusion and opening-cutting sequence.
---

### Skill: Floor Slabs as Submission Prerequisite

**Purpose**  
Enforces the requirement to construct `floor_slabs` before model submission, ensuring deliverable completeness.

**When to Use**  
When the deliverable requires "room floors" (as specified in the work order). Required before `publish` to avoid rejection due to missing `floor_slabs`.

**Inputs / Expected Context**  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (from `extrude_and_cut`)  

**Workflow**  
1. **Reuse Wall Sequence**: [reuse skill: extrude_and_cut | when: wall footprints and door positions are available | provides: walls_with_openings]  
2. **Construct Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` as a prerequisite for submission.  
3. **Verify Outputs**: Confirm `floor_slabs` appears in `available_outputs` before invoking `publish`.

**Verification**  
Check that `floor_slabs` is present in `available_outputs` and that `publish` completes without rejection.

**Constraints / Guardrails**  
- **Mandatory Order**: `build_floor_slabs` must precede `publish`.  
- **Dependency Chain**: `extrude_and_cut` must complete successfully to provide `walls_with_openings` for validation.  
- **No Redundancy**: Does not include unnecessary steps like `split_intersections` or `weld_endpoints`.  

**Output**  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (from `extrude_and_cut`)
