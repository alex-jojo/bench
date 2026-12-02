

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Supported Rules:**  
1. **Calibrate Sheets:** Always calibrate `east_metric` and `west_metric` first to align fragments.  
2. **Stitch Sheets:** Combine fragments into `assembled_plan` using `stitch_sheets`.  
3. **Extract Axes:** Use `extract_wall_axes` to define wall boundaries.  
4. **Split Intersections:** Apply `split_intersections` to resolve crossing axes.  
5. **Weld Endpoints:** Merge coincident endpoints via `weld_endpoints`.  
6. **Build Footprints:** Generate wall footprints with `build_wall_footprints`.  
7. **Conditional Steps:**  
   - **Door Positions (`door_positions`):** After initial steps, use `resolve_door_positions` and publish.  
   - **Floor Slabs (`floor_slabs`):** After initial steps, trace rooms (`trace_rooms`) and build slabs (`build_floor_slabs`), then publish.  
   - **Walls with Openings (`walls_with_openings`):** After initial steps, extrude walls (`extrude_walls`), resolve door positions, and cut openings (`cut_openings`), then publish.  
   - **Complete Model (`complete_model`):** Include all conditional steps (trace rooms, build slabs, extrude walls, resolve door positions, cut openings) before publishing.  

**Applicability:**  
- **Required:** Calibrate, stitch, extract axes, split, weld, and build footprints are universal for all targets.  
- **Conditional:** Target-specific steps (resolve door positions, trace rooms, extrude walls, cut openings) are added based on deliverable requirements.  

**Unresolved Cases:**  
- **R10:** Failed due to `trace_rooms` failure, but no alternative rule was tested.  
- **R15:** Failed despite correct steps, suggesting potential edge cases in `publish` logic.  

**Preserved Alternatives:**  
- If `resolve_door_positions` fails, retry with `calibrate_mosaic` (not shown in trajectories).  
- If `trace_rooms` fails, use `inspect` to re-evaluate available outputs.  

**Key Insight:**  
The skill emphasizes a fixed sequence of foundational steps (calibration, stitching, axes, splitting, welding, footprints) followed by target-specific refinements, ensuring minimal calls while adhering to the "single-use" constraint.