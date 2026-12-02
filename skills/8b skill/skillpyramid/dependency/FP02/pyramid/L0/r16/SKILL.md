---
name: dependency-fp02-r16
description: |
  Skill: Building Floor Slabs is Required for Complete Model
---

### Skill: Building Floor Slabs is Required for Complete Model  
**Supported Rules**:  
- **Provisional Rule**: The `build_floor_slabs` tool must be executed to produce `floor_slabs`, a required component for the `complete_model`.  
- **Applicability**: This rule applies when the `complete_model` deliverable depends on both walls with openings and floor slabs.  

**Observations**:  
- In trajectory **R16**, the final `publish` step failed despite completing all other steps (e.g., `cut_openings`, `trace_rooms`).  
- The inventory after step 7 included `walls_with_openings`, `room_boundaries`, and other wall-related outputs but **did not include `floor_slabs`**.  
- The `starting_stock` and intermediate steps omitted `build_floor_slabs`, which is the sole tool producing `floor_slabs`.  

**Untested Possibilities**:  
- Alternative workflows might prioritize other tools (e.g., `calibrate_east_sheet` or `stitch_sheets`) if `floor_slabs` were not required. However, the task explicitly mentions "room floors" as part of the deliverable, making `floor_slabs` critical.  

**Evidence Rules Out**:  
- The absence of `floor_slabs` in the final inventory directly correlates with the `publication_rejected` outcome, confirming its necessity.  

**Unresolved Cases**:  
- If `floor_slabs` were not required, the trajectory might succeed, but the task description explicitly mandates room floors. Thus, this rule is **instance-specific** and cannot be generalized.  

**Citation**: Trajectory **R16** (step 8, `publish` failure) and inventory gaps confirm the rule.
