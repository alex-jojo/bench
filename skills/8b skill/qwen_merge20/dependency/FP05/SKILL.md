

```markdown
# Skill: FP05 Work Order Execution Guide

## Application Procedure
1. **Stitch Sheets**  
   - Use `stitch_sheets` to assemble `assembled_plan` from `source_sheets`.  
   - **Condition**: Required if starting_stock includes fragmented sheets.  
   - **Output**: `assembled_plan` (prerequisite for wall axis extraction).  

2. **Extract Wall Axes**  
   - Run `extract_wall_axes` to generate `wall_axes`.  
   - **Condition**: Required if `assembled_plan` is present.  
   - **Output**: `wall_axes` (foundation for wall network).  

3. **Split Intersections**  
   - Execute `split_intersections` to produce `split_axes`.  
   - **Condition**: Required to resolve axis crossings.  
   - **Output**: `split_axes` (input for wall network formation).  

4. **Weld Endpoints**  
   - Use `weld_endpoints` to create `wall_network`.  
   - **Condition**: Required for door position resolution and wall extrusion.  
   - **Output**: `wall_network` (prerequisite for `resolve_door_positions` and `build_wall_footprints`).  

5. **Build Wall Footprints**  
   - Run `build_wall_footprints` to generate `wall_footprints`.  
   - **Condition**: Required to define foundational wall structures.  
   - **Output**: `wall_footprints` (input for wall extrusion).  

6. **Extrude Walls**  
   - Execute `extrude_walls` to produce `wall_solids`.  
   - **Condition**: Required for cutting openings and floor slab construction.  
   - **Output**: `wall_solids` (prerequisite for `cut_openings` and `build_floor_slabs`).  

7. **Resolve Door Positions**  
   - Use `resolve_door_positions` to generate `door_positions`.  
   - **Condition**: Requires `wall_network` (from step 4).  
   - **Output**: `door_positions` (input for `cut_openings`).  

8. **Cut Openings**  
   - Run `cut_openings` to create `walls_with_openings`.  
   - **Condition**: Requires `wall_solids` (step 6) and `door_positions` (step 7).  
   - **Output**: `walls_with_openings` (deliverable for door openings).  

9. **Trace Rooms**  
   - Execute `trace_rooms` to produce `room_boundaries`.  
   - **Condition**: Required for floor slab alignment.  
   - **Output**: `room_boundaries` (prerequisite for `build_floor_slabs`).  

10. **Build Floor Slabs**  
    - Run `build_floor_slabs` to generate `floor_slabs`.  
    - **Condition**: Requires `room_boundaries` (step 9) and `wall_solids` (step 6).  
    - **Output**: `floor_slabs` (mandatory deliverable).  

11. **Submit**  
    - Use `publish` to finalize the deliverable **only if** all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in inventory.  
    - **Condition**: All deliverable artifacts must be present.  

---

## Conditional Rules
- **Wall Network Dependency**:  
  - `resolve_door_positions` and `cut_openings` require `wall_network` (from step 4).  
  - **Exception**: If `wall_network` is pre-existing, steps 4–7 may be skipped, but this is untested.  

- **Floor Slab Prerequisites**:  
  - `build_floor_slabs` depends on `room_boundaries` (step 9) and `wall_solids` (step 6).  
  - **Exception**: If `room_boundaries` are inferred from `assembled_plan`, `trace_rooms` may be skipped, but this is unverified.  

- **Door Position Resolution**:  
  - `resolve_door_positions` must follow `weld_endpoints` (step 4).  
  - **Exception**: If door positions are pre-defined, this step may be bypassed, but this is not confirmed.  

- **Order of Operations**:  
  - `extrude_walls` (step 6) must precede `cut_openings` (step 8).  
  - `trace_rooms` (step 9) must precede `build_floor_slabs` (step 10).  

---

## Unresolved Cases
1. **Alternative Path for Door Positions**:  
   - Could `resolve_door_positions` work without `wall_network` in other configurations?  
   - **Evidence**: This instance rules it out, but other workflows may differ.  

2. **Wall Solids as Input**:  
   - Could `cut_openings` bypass `extrude_walls` if `wall_solids` are pre-existing?  
   - **Evidence**: Starting_stock lacks `wall_solids`, so this is untested.  

3. **Room Boundaries via Alternative Methods**:  
   - Could `room_boundaries` be derived from `assembled_plan` instead of `trace_rooms`?  
   - **Evidence**: This instance uses `trace_rooms`, but other methods are unexplored.  

4. **Redundant Steps**:  
   - Could `split_intersections` or `calibrate_mosaic` be omitted without affecting outcomes?  
   - **Evidence**: This instance includes them, but their necessity is not universally confirmed.  

---

## Notes
- **Inventory Validation**: Always check `available_outputs` before executing a tool.  
- **Submission Safety**: Only use `publish` when all deliverables are confirmed in inventory.  
- **Work Unit Management**: Prioritize steps with higher resource costs (e.g., `build_floor_slabs` uses 5 work units).  
- **Tool Reuse**: Reuse outputs like `assembled_plan` and `wall_network` to avoid redundant processing.  

```