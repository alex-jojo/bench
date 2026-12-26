

```markdown
# Floor-Plan Model Assembly Skill (FP07)

## Application Procedure
1. **Assemble Plan**:  
   - Use `stitch_sheets` to register fragments (`assembled_plan`).  
   - If `assembled_plan` is already in inventory, skip this step.  

2. **Calibrate Fragments**:  
   - If `east_metric` or `west_metric` are missing, execute `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.  
   - If `assembled_plan` is present, calibration is unnecessary (as per R12).  

3. **Extract Wall Axes**:  
   - Run `extract_wall_axes` to define wall boundaries.  

4. **Split and Weld Axes**:  
   - Use `split_intersections` and `weld_endpoints` to form a coherent `wall_network`.  

5. **Build Wall Footprints**:  
   - Execute `build_wall_footprints` to generate 2D wall outlines.  

6. **Extrude Walls**:  
   - Run `extrude_walls` to create full-height `wall_solids` (required for openings).  

7. **Trace Rooms**:  
   - Use `trace_rooms` to define `room_boundaries` (critical for floor slabs and door positioning).  

8. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` after ensuring `wall_network`, `room_boundaries`, and `assembled_plan` are available.  

9. **Cut Openings**:  
   - Run `cut_openings` to produce `walls_with_openings` using `door_positions` and `wall_solids`.  

10. **Build Floor Slabs**:  
    - Use `build_floor_slabs` after `room_boundaries` is generated (validated in R13).  

11. **Publish**:  
    - Submit using `publish` only if all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`) are in inventory.  

---

## Conditional Rules
- **Calibration Dependency**:  
  - If `assembled_plan` is absent, execute `stitch_sheets` and calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`).  
  - If `assembled_plan` is present, skip calibration (R12).  

- **Extrusion Requirement**:  
  - `walls_with_openings` **requires** `extrude_walls` to generate `wall_solids` (R05, R09).  
  - Skipping `extrude_walls` invalidates `cut_openings` (R04).  

- **Floor Slab Prerequisite**:  
  - `build_floor_slabs` depends on `trace_rooms` producing `room_boundaries` (R08, R13).  
  - If `room_boundaries` are missing, `floor_slabs` cannot be built (R08).  

- **Door Positioning**:  
  - `resolve_door_positions` requires `wall_network`, `room_boundaries`, and `assembled_plan` (R03, R12).  
  - If any of these are absent, `door_positions` cannot be resolved (R07).  

- **Submission Check**:  
  - `publish` is only valid if `floor_slabs` and `walls_with_openings` are present (R02, R19).  
  - Missing outputs void the candidate (R04).  

---

## Unresolved Cases
1. **Calibration Alternatives**:  
   - If `assembled_plan` is missing, could `calibrate_mosaic` replace fragment-specific calibration? (R12).  

2. **Extrusion Exceptions**:  
   - Could `cut_openings` operate directly on `wall_footprints` without `extrude_walls`? (R04, R05).  

3. **Door Positioning Paths**:  
   - Is `resolve_door_positions` strictly required, or could door positions be inferred from `wall_axes`? (R03).  

4. **Room Boundary Alternatives**:  
   - Could `room_boundaries` be derived from `wall_network` or `assembled_plan` without `trace_rooms`? (R13).  

5. **Work Unit Constraints**:  
   - Could publication failures stem from insufficient work units rather than missing outputs? (R02).  

---

## Notes
- **Single-Use Processing**: Repeating steps or using missing inputs voids the candidate (R04).  
- **Inventory Validation**: Always check `available_outputs` before executing tools (R01).  
- **Instance-Specific Validity**: This skill is tailored to FP07’s starting stock (pre-calibrated fragments, `assembled_plan`). Generalization requires testing.  
``` 

This skill integrates all critical dependencies, conditional steps, and unresolved ambiguities from the sources, ensuring a robust workflow for the FP07 instance.