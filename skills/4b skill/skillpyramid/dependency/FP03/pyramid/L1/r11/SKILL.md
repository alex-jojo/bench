---
name: dependency-fp03-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that the required output `door_positions` is achieved by sequentially applying `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, and `resolve_door_positions`, followed by `publish`. These steps are necessary to build the wall network, trace room boundaries, and resolve door positions in model coordinates.  

**Observed Conditions:**  
- **Available Outputs:** `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, `west_metric`, and finally `door_positions` (after step 5).  
- **Process Score:** Incrementally increases to 1.0, indicating all required operations were completed without failure.  
- **Final Outcome:** `publish` was accepted, confirming `door_positions` met the target.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `resolve_door_positions` have been bypassed by directly using `assembled_plan` to infer door positions?  
- **Ruled Out:** The tools explicitly require `resolve_door_positions` to produce `door_positions`, and no alternative tool in the inventory generates this output. The trajectory’s success depends on this step, making it a necessary, not optional, part of the workflow.  

**Alternative Explanations:**  
- The `assembled_plan` might have been used to infer door positions, but the trajectory explicitly uses `resolve_door_positions`, which is the only tool that produces `door_positions`.  
- The sequence of steps (e.g., `split_intersections` before `weld_endpoints`) is critical for constructing the wall network, but no evidence contradicts this order.  

**Key Rule:**  
`resolve_door_positions` is the sole tool that generates `door_positions`, and its application is mandatory for the task’s success.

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
2. Apply extract_wall_axes tool to generate wall axes
3. Apply split_intersections tool to process intersection axes
4. Apply weld_endpoints tool to construct wall network
5. Apply trace_rooms tool to identify room boundaries
6. [reuse skill: resolve-door-positions | when: wall_axes and split_axes are available | provides: door_positions]
7. Apply publish tool to finalize deliverable

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
