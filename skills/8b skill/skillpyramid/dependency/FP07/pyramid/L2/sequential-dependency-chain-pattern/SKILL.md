---
name: sequential-dependency-chain-pattern
description: |
  High-level pattern for task execution requiring sequential prerequisite steps with dependent outputs
---

### Sequential Dependency Chain Pattern

**Purpose**  
Define a workflow where each step's output is a prerequisite for subsequent operations, ensuring dependencies are met before final deliverables.

**When to Use**  
When tasks require strict ordering of operations where intermediate outputs enable later steps, such as wall preparation, room tracing, or deliverable finalization.

**Inputs / Expected Context**  
- Available outputs from prior steps (e.g., `wall_network`, `room_boundaries`, `wall_solids`)  
- Required tools for each sequential phase (e.g., `weld_endpoints`, `trace_rooms`, `build_floor_slabs`)  
- Target deliverable specifying final output (e.g., `door_positions`, `walls_with_openings`, `floor_slabs`)

**Workflow**  
1. **Preparation Phase**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints`  
   - Establish structural foundation for subsequent steps  

2. **Boundary Definition**  
   - `trace_rooms` → identify spatial boundaries (`room_boundaries`)  
   - Required for room-based operations (e.g., floor slabs, door positioning)  

3. **Transformation Phase**  
   - Conditional execution based on deliverable:  
     - *For door openings*: `extrude_walls` → `cut_openings`  
     - *For floor slabs*: `build_floor_slabs`  
     - *For final model*: `resolve_door_positions` → `cut_openings`  

4. **Finalization**  
   - `publish` only when all prerequisites are met  
   - Validate inventory completeness before submission  

**Verification**  
- Confirm each step's output is present in `available_outputs`  
- Ensure no missing prerequisites (e.g., `wall_solids` for `cut_openings`)  
- Check `publication_accepted` status after final step  

**Constraints / Guardrails**  
- Strict order: Earlier steps must complete before later dependencies  
- Single-use tools: Repeating steps voids the candidate  
- Context-specific: Adapts to deliverable type (e.g., door positions vs. floor slabs)  

**Output**  
- Validated sequence of operations producing required deliverable  
- `publication_accepted` status confirming task completion
