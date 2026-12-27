---
name: dependency-fp03-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that the required output `door_positions` was not generated, leading to a failed publication. The process relied on steps like `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but none of these produce `door_positions`. The `resolve_door_positions` tool, which directly generates the required output, was never invoked.  

**Observations:**  
- **Confirmed:** `split_axes`, `wall_network`, and `wall_footprints` were produced, but these are unrelated to door positioning.  
- **Rejected:** `publish` failed because `door_positions` was missing from the inventory.  

**Untested Possibility:**  
The trajectory does not test whether `resolve_door_positions` could be applied after `split_intersections` or `weld_endpoints` to generate `door_positions`.  

**Evidence Rules Out:**  
- `build_wall_footprints` and other steps do not contribute to `door_positions`, as their rewards were 0.  
- The absence of `door_positions` in the final inventory definitively rules out alternative paths that rely on indirect methods for door positioning.  

**Alternative Explanations:**  
- The failure could stem from a missing tool (`resolve_door_positions`) rather than a workflow error.  
- The required output might have been achievable via an untried sequence (e.g., `split_intersections` → `resolve_door_positions`), but this was not explored.  

**Applicability:**  
The skill highlights that the workflow must explicitly include `resolve_door_positions` to meet the target, as no other steps in the trajectory fulfill this requirement.

# Resolve Door Positions

## Purpose
Locate door openings within wall structures using predefined axes and intersection data.

## When to Use
When wall axes and split intersection axes are available to define door placement in model coordinates.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- wall_solids: Wall structures for opening placement

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. Apply split_intersections
3. Apply weld_endpoints
4. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
5. Apply build_wall_footprints

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
