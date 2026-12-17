

### Reusable Skill: Wall and Room Structure Preparation for Floor-Plan Tasks

**Supported Rules and Applicability:**
1. **Core Wall Preparation Sequence**  
   - **`extract_wall_axes`** → **`split_intersections`** → **`weld_endpoints`**  
     *This trio is essential for all tasks involving walls, regardless of the target output. It ensures wall axes are cleaned and connected into a network.*  
     - **Applicability**: All trajectories (R01–R20) that require walls or door positions.  
     - **Counterexample**: R03 failed to publish before cutting openings, highlighting the need to resolve door positions first.  

2. **Conditional Steps Based on Target Output**  
   - **For Door Positions (e.g., R01, R06)**:  
     - **`resolve_door_positions`** → **`publish`**  
       *After wall preparation, resolve door positions directly.*  
       - **Unresolved Case**: R06 failed due to missing wall solids, suggesting dependencies on prior steps.  
   - **For Floor Slabs (e.g., R02, R12)**:  
     - **`build_wall_footprints`** → **`extrude_walls`** → **`trace_rooms`** → **`build_floor_slabs`** → **`publish`**  
       *Builds room boundaries and floors after wall structure is defined.*  
       - **Counterexample**: R07 failed to publish without trace_rooms, emphasizing the need for room boundaries.  
   - **For Complete Models (e.g., R03, R10, R16)**:  
     - **`resolve_door_positions`** → **`cut_openings`** → **`trace_rooms`** → **`build_floor_slabs`** → **`publish`**  
       *Combines door openings and floor slabs for final models.*  
       - **Unresolved Case**: R03 failed due to missing wall_solids, indicating missing intermediate steps.  

3. **Order of Operations**  
   - **Always**: Wall preparation (**extract**, **split**, **weld**) → **Conditional steps** → **Publish**.  
   - **Critical Dependency**: **`resolve_door_positions`** must precede **`cut_openings`** (e.g., R03 failed when skipping this).  

**Unresolved Cases**:  
- **R03/R04/R09**: Failed due to missing steps (e.g., wall_solids or trace_rooms).  
- **R06/R07**: Published prematurely without required outputs (e.g., wall_solids).  
- **R17**: Failed due to missing floor_slabs, highlighting the need for trace_rooms.  

**Skill Summary**:  
This skill ensures wall structure preparation and conditional task-specific steps (door positions, floor slabs, or complete models) are executed in the correct order. It adapts to different targets while maintaining core wall processing as a prerequisite.