

```markdown
# Reusable Skill: Floor-Plan Construction Sequence

**Supported Rules:**
1. **Stitch Sheets First**  
   - **Applicability**: Always start with `stitch_sheets` to combine east/west fragments (e.g., R01, R03, R06).  
   - **Observation**: Trajectory R01 (success) shows `stitch_sheets` as the first step, while R02 (failure) skips it, leading to incomplete outputs.

2. **Extract Wall Axes**  
   - **Applicability**: Required for room tracing and door positioning (R01, R03, R12).  
   - **Observation**: R03 (success) uses `extract_wall_axes` before resolving door positions, whereas R11 (failure) skips it, causing a `candidate_void`.

3. **Split Intersections and Weld Endpoints**  
   - **Applicability**: Essential for wall network formation (R01, R06, R18).  
   - **Observation**: R06 (success) includes `split_intersections` and `weld_endpoints`, while R05 (failure) skips `split_intersections`, leading to a rejected publication.

4. **Build Wall Footprints and Trace Rooms**  
   - **Applicability**: Required for floor slab and door position tasks (R01, R03, R13).  
   - **Observation**: R13 (success) traces rooms before building slabs, whereas R04 (failure) skips room tracing, missing critical data.

5. **Target-Specific Final Steps**  
   - **Floor Slabs**: Use `build_floor_slabs` (R01, R13).  
   - **Door Positions**: Use `resolve_door_positions` (R03, R12).  
   - **Walls with Openings**: Use `cut_openings` after resolving doors (R06, R14).  
   - **Observation**: R02 (failure) skips `cut_openings` after resolving doors, leading to rejection.

**Unresolved Cases:**  
- **R05** (failure): Skipped `split_intersections` despite having `assembled_plan` in starting stock, highlighting ambiguity in when this step is required.  
- **R11** (failure): `resolve_door_positions` failed due to missing wall axes, indicating dependency on earlier steps.  

**Applicability Check**:  
- **Success Cases**: All trajectories with `task_success: true` follow the sequence of `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → target-specific step → publish`.  
- **Failure Cases**: Missing or out-of-order steps (e.g., R02 skips `cut_openings`, R05 skips `split_intersections`) result in publication rejections.  

**Skill Validity**:  
- This sequence ensures all required outputs (e.g., `floor_slabs`, `door_positions`, `walls_with_openings`) are generated in the correct order, minimizing redundant steps and avoiding voided candidates.  
- Resolved contradictions in R01 (success) and R02 (failure) confirm the rule that `cut_openings` must follow `resolve_door_positions` for wall models.  
```