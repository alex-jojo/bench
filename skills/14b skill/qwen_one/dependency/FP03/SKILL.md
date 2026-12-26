

### Reusable Skill for Floor-Plan Work Orders

#### **Supported Rules**
1. **Assemble Drawing Fragments**  
   - If `assembled_plan` is missing, **calibrate both east and west sheets**, then **stitch_sheets** to combine fragments.  
   - *Observation*: Trajectories R01, R03, R07, R17 required this for `assembled_plan` before proceeding.

2. **Process Wall Geometry**  
   - **Extract wall axes** → **Split intersections** → **Weld endpoints** to form a connected wall network (`wall_network`).  
   - *Observation*: All successful cases (e.g., R01, R03, R05) followed this sequence to prepare walls.

3. **Identify Rooms**  
   - Use **trace_rooms** to generate `room_boundaries` before building floor slabs or resolving door positions.  
   - *Observation*: Failed attempts (e.g., R07, R19) skipped `trace_rooms`, leading to rejected submissions.

4. **Deliver Floor Slabs**  
   - After `room_boundaries`, execute **build_floor_slabs**.  
   - *Observation*: R01, R12, R20 succeeded by completing this step before publishing.

5. **Prepare Walls with Openings**  
   - **Extrude walls** to create `wall_solids`, then **resolve_door_positions** → **cut_openings** to produce `walls_with_openings`.  
   - *Observation*: R05, R09, R16 succeeded by following this chain; failures (R02, R04) omitted `cut_openings`.

6. **Submission Requirements**  
   - **Publish only when all required outputs are confirmed**:  
     - For `floor_slabs`: Ensure `floor_slabs` is in inventory.  
     - For `door_positions`: Ensure `door_positions` is confirmed.  
     - For `complete_model`: Require both `floor_slabs` and `walls_with_openings`.  
   - *Observation*: Rejected submissions (e.g., R02, R04, R06) lacked required outputs at publish time.

#### **Unresolved Alternatives**  
- **Order of `extrude_walls` vs. `trace_rooms`**: Some trajectories (e.g., R05, R09) extruded walls before tracing rooms, while others (e.g., R18) traced rooms first. Both succeeded, suggesting flexibility if `wall_solids` is not required.  
- **Redundant Steps**: Trajectory R04 attempted `build_floor_slabs` unnecessarily, but the system did not penalize it. Future tasks should verify if steps are already completed.

#### **Application Guidelines**  
- Always check `starting_stock` to skip completed steps (e.g., avoid recalibrating sheets if `assembled_plan` is already present).  
- Prioritize dependencies: `assembled_plan` → wall geometry → room tracing → output-specific steps (floor slabs, door positions, or wall openings).  
- Validate inventory before publishing to avoid rejected submissions.  

This skill ensures minimal calls by reusing existing outputs and adhering to task-specific dependencies.