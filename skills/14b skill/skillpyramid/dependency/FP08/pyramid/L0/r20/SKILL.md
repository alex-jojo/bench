---
name: dependency-fp08-r20
description: |
  Provisional Skill: Assemble Complete Floor-Plan Model
---

### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
- **Sequence Dependency**: To deliver `complete_model`, **build_floor_slabs** must precede **extrude_walls** (trajectory R20: steps 1→2).  
- **Precondition for Openings**: **resolve_door_positions** must occur before **cut_openings** (trajectory R20: steps 3→4).  
- **Inventory Utilization**: Reuse `wall_footprints` (from starting_stock) as input for **extrude_walls** to generate `wall_solids`.  

**Applicability**  
- Starting_stock must include `assembled_plan`, `wall_footprints`, `wall_network`, and `split_axes` (as in R20).  
- Required outputs: `floor_slabs`, `walls_with_openings`, and `complete_model` (via **publish**).  

**Unresolved Cases**  
- **Untested Possibility**: Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `metric_mosaic` is already in starting_stock? (Not ruled out by evidence.)  
- **Evidence Rules Out**: No need to **stitch_sheets** or **trace_rooms** if `assembled_plan` and `room_boundaries` are already present in starting_stock (as in R20).  

**Trajectory Reference**  
- R20: Steps 1–5 confirm the sequence: `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Alternative Explanations**  
- If `wall_solids` were already in starting_stock, **extrude_walls** could be skipped.  
- **resolve_door_positions** might be redundant if `door_positions` are precomputed in starting_stock.  

---  
This skill assumes the provided starting_stock and required_output match the context of R20. Adjustments may be needed for variants with missing preconditions.
