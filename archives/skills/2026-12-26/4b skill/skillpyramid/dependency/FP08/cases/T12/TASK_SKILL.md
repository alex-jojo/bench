# Floor-Plan Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the floor-plan model by integrating room floors, walls, and scheduled door openings using existing drawing components and validated processing steps.

## Possible Strategies
1. Validate starting_stock components (e.g., wall_axes, split_axes, wall_network)  
2. Sequentially process wall/room components:  
   - Extract wall axes  
   - Split intersections  
   - Weld endpoints  
   - Build wall footprints  
   - Trace rooms  
   - Resolve door positions  
   - Cut openings  
   - Build floor slabs  
3. Assemble final model using pre-calibrated outputs (e.g., assembled_plan, metric_mosaic)  

## Retrieved Lessons
- **floor-plan-sequential-construction**: Follow fixed order of wall/room processing steps.  
- **dependency-fp08-r12**: Floor slabs depend on room_boundaries and wall_footprints.  
- **dependency-fp08-r06**: Door openings require explicit `cut_openings` step.  

## Execution Checklist
1. **Inspect** to confirm available_outputs includes:  
   - `assembled_plan`  
   - `metric_mosaic`  
   - `wall_axes`  
   - `split_axes`  
   - `wall_network`  

2. **Extract Wall Axes** (extract_wall_axes) to define wall boundaries.  
3. **Split Intersections** (split_intersections) to refine axis intersections.  
4. **Weld Endpoints** (weld_endpoints) to create continuous wall network.  
5. **Build Wall Footprints** (build_wall_footprints) using wall_axes and split_axes.  
6. **Trace Rooms** (trace_rooms) to define room boundaries from wall_network.  
7. **Resolve Door Positions** (resolve_door_positions) to locate openings in model coordinates.  
8. **Cut Openings** (cut_openings) to modify wall_solids with door positions.  
9. **Build Floor Slabs** (build_floor_slabs) using room_boundaries and wall_footprints.  
10. **Publish** (publish) when all deliverables (`floor_slabs`, `walls_with_openings`, `complete_model`) are confirmed.  

## Cautions
- Ensure `wall_solids` exist before cutting openings.  
- Verify `metric_mosaic` calibration for accurate assembly.  
- Do not skip `cut_openings` step if `walls_with_openings` is required.  
- If `publish` fails, check for missing artifacts (e.g., unprocessed intersections).  
- Current observations always override this skill.