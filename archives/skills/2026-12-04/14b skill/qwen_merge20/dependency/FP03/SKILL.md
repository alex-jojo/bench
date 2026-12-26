

```markdown
# Skill: Assemble Complete Model via Floor Slabs and Wall Openings

**Application Procedure**  
To deliver `complete_model`, execute the following steps in sequence:  

1. **Calibrate Fragments**  
   - Run `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`.  
   - Use `stitch_sheets` to combine fragments into `assembled_plan`.  

2. **Extract Wall Geometry**  
   - Use `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.  
   - Apply `split_intersections` to `wall_axes` to create `split_axes`.  
   - Run `weld_endpoints` on `split_axes` to form a connected `wall_network`.  

3. **Define Room Boundaries**  
   - Execute `trace_rooms` on `wall_network` to produce `room_boundaries`.  

4. **Build Floor Slabs**  
   - Use `build_floor_slabs` with `room_boundaries` and `assembled_plan` to generate `floor_slabs`.  

5. **Prepare Wall Openings**  
   - Run `build_wall_footprints` to generate `wall_footprints`.  
   - Use `extrude_walls` on `wall_footprints` to create `wall_solids`.  
   - Execute `resolve_door_positions` on `wall_solids` to locate openings and generate `door_positions`.  
   - Apply `cut_openings` to `wall_solids` and `door_positions` to produce `walls_with_openings`.  

6. **Submit**  
   - Only use `publish` when both `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

---

**Conditional Rules**  
- **Dependency Chains**:  
  - `stitch_sheets` must precede `extract_wall_axes` (R01, R10).  
  - `trace_rooms` is required for `build_floor_slabs` (R01, R07, R12).  
  - `extrude_walls` → `resolve_door_positions` → `cut_openings` is mandatory for `walls_with_openings` (R04, R17, R18).  
- **Inventory Validation**:  
  - `publish` fails if `floor_slabs` or `walls_with_openings` are missing (R02, R19).  
  - Reusing `wall_network` or `split_axes` from `starting_stock` is allowed (R09, R12).  
- **Single-Use Processing**:  
  - Repeating any step (e.g., re-running `extrude_walls`) voids the candidate (R04, R14).  

---

**Unresolved Cases**  
- **Alternative Paths**:  
  - Could `calibrate_mosaic` replace `stitch_sheets` if `assembled_plan` is already in `starting_stock`?  
  - Might `trace_rooms` bypass `split_intersections`/`weld_endpoints` if `wall_axes` are topologically complete (R12)?  
- **Input Dependencies**:  
  - Is `resolve_door_positions` strictly dependent on `wall_solids` or could it use `wall_footprints` (R15)?  
  - Does `build_floor_slabs` require `assembled_plan` or can it use `room_boundaries` alone (R20)?  
- **Ruled Out**:  
  - Skipping `trace_rooms` invalidates `floor_slabs` (R02, R07).  
  - `cut_openings` cannot bypass `extrude_walls` (R04, R17).  

---

**Notes**  
- This workflow assumes `starting_stock` includes `wall_network`, `split_axes`, and `assembled_plan`. If not, `stitch_sheets` and `extract_wall_axes` must be executed first.  
- A single trajectory cannot confirm universal rules; alternative sequences (e.g., reordering `resolve_door_positions` before `extrude_walls`) remain untested.  
```