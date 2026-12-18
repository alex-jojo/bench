

```markdown
# Floor-Plan Model Construction Skill (FP01)

## Application Procedure
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.  
   - Stitch fragments with `stitch_sheets` to create `assembled_plan`.  

2. **Extract and Refine Wall Axes**  
   - Extract wall axes with `extract_wall_axes` → split intersections with `split_intersections` → weld endpoints with `weld_endpoints` to form `wall_network`.  

3. **Build Wall Solids**  
   - Extrude walls with `extrude_walls` to generate `wall_solids`.  

4. **Resolve Door Positions**  
   - Use `resolve_door_positions` to determine door placements, requiring `wall_network` and `wall_solids` as inputs.  

5. **Cut Openings**  
   - Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.  

6. **Trace Rooms**  
   - Use `trace_rooms` to identify `room_boundaries` based on `walls_with_openings` and `wall_network`.  

7. **Build Floor Slabs**  
   - Execute `build_floor_slabs` using `room_boundaries` and `wall_network` to generate `floor_slabs`.  

8. **Publish**  
   - Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are present before using `publish`.  

---

## Conditional Rules
### Dependencies
- **`door_positions` requires `wall_network`** (R01, R13, R16).  
- **`walls_with_openings` requires `wall_solids` and `door_positions`** (R04, R05, R11, R17).  
- **`floor_slabs` requires `room_boundaries` and `wall_network`** (R03, R12, R15, R20).  
- **`trace_rooms` requires `wall_solids` and `walls_with_openings`** (R09, R10, R19).  
- **`cut_openings` requires `wall_solids` and `door_positions`** (R04, R05, R11, R17).  

### Order Constraints
- **Calibration → Assembly → Wall Processing** (R02, R09, R14, R19).  
- **Extrude Walls → Resolve Doors → Cut Openings** (R05, R08, R10, R17).  
- **Weld Endpoints → Trace Rooms → Build Floor Slabs** (R02, R12, R20).  

### Inventory Management
- **Reuse completed outputs** (e.g., `assembled_plan`, `wall_network`).  
- **Avoid repeating processing** (e.g., `extrude_walls` cannot be rerun).  
- **Submission requires all deliverables** (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

---

## Unresolved Cases
1. **Alternative Paths**  
   - Could `door_positions` be generated without `wall_network`? (R01, R16)  
   - Could `walls_with_openings` bypass `wall_solids`? (R11, R17)  
   - Could `floor_slabs` omit `room_boundaries`? (R15, R20)  

2. **Tool Reuse Ambiguity**  
   - Is `split_intersections` always required before `weld_endpoints`? (R02, R14)  
   - Could `trace_rooms` be skipped if `room_boundaries` are pre-existing? (R12, R19)  

3. **Generalization Limits**  
   - Does this workflow apply to multi-fragment scenarios? (R02, R19)  
   - Are calibration steps (`calibrate_mosaic`) universally necessary? (R09, R19)  

4. **Missing Dependencies**  
   - Could `cut_openings` operate without `resolve_door_positions`? (R04, R07)  
   - Could `build_floor_slabs` bypass `trace_rooms`? (R12, R15)  

---

## Notes
- **Trajectory-Specific Rules**: This skill is derived from FP01’s observed workflow. Generalization may require additional validation.  
- **Failure Implications**: Omitting any step (e.g., `extrude_walls`, `trace_rooms`) directly causes publication failure (R03, R07, R15).  
- **Tool Constraints**: All tools are single-use; repeating steps invalidates the workflow.  
```