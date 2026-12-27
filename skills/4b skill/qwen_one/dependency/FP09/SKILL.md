

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Rules:**  
1. **Calibrate Sheets:** Begin by calibrating the east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) if not already present in starting_stock.  
2. **Stitch Sheets:** Combine fragments into an assembled plan (`stitch_sheets`).  
3. **Extract Axes:** Extract wall axes (`extract_wall_axes`).  
4. **Split Intersections:** Split axes at intersections (`split_intersections`).  
5. **Weld Endpoints:** Join wall endpoints into a network (`weld_endpoints`).  
6. **Resolve Doors:** Locate door openings (`resolve_door_positions`) if required output is `door_positions`.  
7. **Trace Rooms:** Identify room boundaries (`trace_rooms`) if required output is `floor_slabs` or `complete_model`.  
8. **Build Floors/Walls:** Generate floor slabs (`build_floor_slabs`) or wall footprints (`build_wall_footprints`) as needed.  
9. **Extrude Walls:** Generate full-height walls (`extrude_walls`).  
10. **Cut Openings:** Modify walls for scheduled openings (`cut_openings`) if required output is `walls_with_openings` or `complete_model`.  
11. **Publish:** Submit the required output (`publish`) only after all dependent steps are completed and the output is in the confirmed inventory.  

**Applicability:**  
- **Door Positions:** Resolve doors (`resolve_door_positions`) → Publish.  
- **Floor Slabs:** Trace rooms → Build floors → Publish.  
- **Walls with Openings:** Build footprints → Extrude walls → Cut openings → Publish.  
- **Complete Model:** Combine all steps (trace rooms, build floors, build walls, cut openings) → Publish.  

**Unresolved Cases:**  
- **Missing Starting Stock:** If `assembled_plan` or `room_boundaries` is missing, trace rooms or stitch sheets may fail.  
- **Conflicting Steps:** If `calibrate_east_sheet` is skipped, `stitch_sheets` may not generate `assembled_plan`.  

**Counterexamples:**  
- **R03:** Failed to publish `walls_with_openings` because `cut_openings` was not executed after `extrude_walls`.  
- **R04:** Missed `build_floor_slabs` before publishing, leading to rejection.  

**Key Insight:**  
The required output dictates the final step. Always validate that the output is in the confirmed inventory before publishing. Reuse existing outputs (e.g., `assembled_plan`) to minimize redundant processing.