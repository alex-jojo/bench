---
name: dependency-fp12-r17
description: |
  Provisional Skill: Mandatory Step for Door Openings
---

### Provisional Skill: Mandatory Step for Door Openings

**Supported Rule**:  
To fulfill the requirement for scheduled door openings in the complete model, **`cut_openings`** must be executed **after** **`resolve_door_positions`** and **`extrude_walls`** to produce **`walls_with_openings`**. This step is critical for integrating door positions into the wall solids.

**Applicability**:  
This rule applies when the target deliverable includes walls with scheduled openings (e.g., doors), and the inventory contains **`door_positions`**, **`wall_solids`**, and **`wall_footprints`**. It is required in trajectories where **`walls_with_openings`** is a prerequisite for publication.

**Unresolved Cases**:  
- **Alternative Explanation**: If **`walls_with_openings`** is absent, the failure might stem from missing **`wall_solids`** (e.g., if **`extrude_walls`** was skipped). However, the trajectory confirms **`wall_solids`** exists, so the root cause is definitively the absence of **`cut_openings`**.  
- **Test Case Limitation**: A single trajectory (R17) cannot confirm whether **`cut_openings`** is universally mandatory or context-dependent (e.g., if openings are pre-defined).  

**Citation**:  
Trajectory R17 observes that **`cut_openings`** was omitted, leading to **`walls_with_openings`** missing at publication. This rules out the possibility of skipping **`cut_openings`** in similar cases.  

**Actionable Insight**:  
Ensure **`cut_openings`** is included in workflows requiring door openings, as resolving positions alone does not modify wall geometry.

[reuse skill: resolve-door-positions | when: wall_network and room_boundaries are available | provides: door_positions]

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `split_axes` (from `split_intersections`)  
- `door_positions` (from `resolve-door-positions`)  

**Workflow**  
1. Validate wall network completeness via `weld_endpoints` and `split_intersections`.  
2. Use `resolve-door-positions` to calculate door placements in model coordinates.  
3. Execute `cut_openings` to apply door openings to `wall_solids`.  
4. Produce `walls_with_openings` as required input for publication.  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry and resolved door positions; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`walls_with_openings` for scheduled door openings.
