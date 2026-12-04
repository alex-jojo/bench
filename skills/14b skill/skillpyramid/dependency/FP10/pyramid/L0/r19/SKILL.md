---
name: dependency-fp10-r19
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequence for Structural Components**:  
   - *Build floor slabs* (requires `room_boundaries` from starting stock) must precede wall operations.  
   - *Extrude walls* (requires `wall_network` from starting stock) generates `wall_solids`, which are prerequisites for *cut_openings*.  
   - *Resolve_door_positions* must occur before *cut_openings* to ensure openings align with model coordinates.  

2. **Inventory Dependencies**:  
   - `assembled_plan` and `metric_mosaic` (from starting stock) are non-consumable artifacts; their presence confirms calibration and assembly are complete.  
   - `wall_footprints` (produced by *build_wall_footprints*) are intermediate but not required for final submission.  

**Applicability**  
- Trajectory **R19** succeeded by executing:  
  `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- All required outputs (`floor_slabs`, `walls_with_openings`) were confirmed in the final inventory before submission.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_axes` or `trace_rooms` (available in starting stock) have been reused to validate room boundaries pre-floor slab construction?  
- **Ruled Out**: No evidence supports reordering `extrude_walls` before `build_wall_footprints` (trajectory R19’s success depends on `wall_network` from starting stock, implying footprints are foundational).  

**Alternative Explanations**  
- The success might depend on hidden constraints (e.g., `wall_network` implicitly requiring `wall_axes` from starting stock).  
- `resolve_door_positions` could theoretically precede `extrude_walls`, but this trajectory’s steps suggest door positioning depends on finalized wall solids.  

**Cited Evidence**  
- Trajectory R19 steps 1–6, with final inventory confirming `walls_with_openings` and `floor_slabs` before `publish`.
