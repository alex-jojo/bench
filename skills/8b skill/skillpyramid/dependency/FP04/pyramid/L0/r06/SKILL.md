---
name: dependency-fp04-r06
description: |
  Skill: **Resolving Door Positions Requires Explicit Tool Use**
---

### Skill: **Resolving Door Positions Requires Explicit Tool Use**

**Supported Rules:**  
1. **Critical Step for Door Positions:** The `resolve_door_positions` tool is necessary to generate `door_positions`, which is the required output for the task. This step must be executed **before** publication.  
   - **Applicability:** When the target deliverable is `door_positions`, this tool must be used with valid inputs (e.g., `wall_solids` or `wall_network`).  
   - **Evidence:** The trajectory failed to produce `door_positions`, leading to a rejected publication. The missing `resolve_door_positions` step directly caused the task failure.  

2. **Dependency on Wall Network:** The `resolve_door_positions` tool requires prior processing to create a coherent wall structure (e.g., `wall_network` from `weld_endpoints`).  
   - **Applicability:** Ensure `wall_network` or equivalent is available before invoking `resolve_door_positions`.  
   - **Evidence:** The trajectory included `weld_endpoints` (producing `wall_network`) but skipped `resolve_door_positions`, leaving the required output unfulfilled.  

**Unresolved Cases:**  
- **Alternative Inputs:** Could `door_positions` be derived from other outputs (e.g., `wall_solids` or `assembled_plan`)? The evidence rules this out, as `resolve_door_positions` is the **only tool** producing `door_positions` in the toolset.  
- **Order of Operations:** While `split_intersections` and `weld_endpoints` are valid steps, their placement does not replace the necessity of `resolve_door_positions` for the task.  

**Trajectory Analysis (R06):**  
- **Observation:** The trajectory completed `split_intersections`, `weld_endpoints`, and `build_wall_footprints` but omitted `resolve_door_positions`, resulting in a missing required output.  
- **Outcome:** The publication was rejected due to the absence of `door_positions`, confirming the criticality of the missing step.  

**Recommendation:**  
Always verify the presence of `resolve_door_positions` in the workflow when `door_positions` is required. This step cannot be inferred from other outputs and must be explicitly executed.
