---
name: dependency-fp01-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory for work order `floor-plan-FP01-training-R13` failed to generate the required output `door_positions`, which is necessary for submission. The observed steps (extract_wall_axes, split_intersections, weld_endpoints, build_wall_footprints) are irrelevant to resolving door positions, as the required tool `resolve_door_positions` was never invoked.  

**Supported Rules:**  
1. **Required Output Dependency:** The target `door_positions` must be explicitly generated via `resolve_door_positions` (no other tool produces this output).  
2. **Single-Use Processing:** Repeating or skipping critical steps (e.g., `resolve_door_positions`) voids the candidate, as seen in the rejected submission.  
3. **Inventory Rules:** Starting stock (`source_sheets`, `assembled_plan`, etc.) does not include `door_positions`, so it cannot be assumed as available.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `door_positions` be inferred from wall_network or split_axes without explicit resolution? The evidence rules this out, as `resolve_door_positions` is the only tool that produces `door_positions`.  
- **Alternative Explanation:** The failure might stem from missing intermediate steps (e.g., `extrude_walls` or `trace_rooms`) that could enable door position resolution, but these are not required by the target.  

**Trajectory ID:** `R13`  
**Observations:**  
- `door_positions` absent in final inventory.  
- `resolve_door_positions` never called.  
- Submission rejected due to missing required output.

# dependency-fp01-r13

## Purpose
Provide a reusable capability to address missing door positions by delegating to a specialized wall modification skill.

## When to Use
When diagnosing failures related to missing `door_positions` output in architectural modeling workflows.

## Inputs / Expected Context
- Inventory state of the work order
- Trajectory ID and submission status
- Evidence of failed steps and missing outputs

## Workflow
1. [reuse skill: wall_modification | when: door_positions missing | provides: resolve_door_positions]  
2. Verify that `door_positions` is generated and available in the inventory.  
3. Confirm that critical steps like `resolve_door_positions` were explicitly called.  
4. Ensure starting stock does not contain `door_positions` unless explicitly generated.  

## Verification
Confirm that `door_positions` is present in the inventory and that the workflow correctly delegates to `wall_modification` for resolution.

## Constraints / Guardrails
- Cannot skip or repeat critical steps like `resolve_door_positions`.  
- Must ensure `wall_modification` is used when door position resolution is required.  
- Validate that `door_positions` is explicitly generated and not inferred from other outputs.  

## Output
Diagnostic analysis of the work order failure, ensuring proper delegation to `wall_modification` for door position resolution.
