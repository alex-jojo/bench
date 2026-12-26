---
name: dependency-fp11-r06
description: |
  Provisional Skill: Resolve Door Positions After Wall Axes Extraction
---

### Provisional Skill: Resolve Door Positions After Wall Axes Extraction

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** extracting wall axes (`wall_axes`) or assembling the plan (`assembled_plan`). This step is required to generate the `door_positions` output, which is necessary for successful publication.

**Applicability**:  
- Observed in trajectory **R06**: The team extracted `wall_axes` (step 3) but skipped `resolve_door_positions`, leading to a failed publication attempt (step 4).  
- The `door_positions` output was never generated, confirming that `resolve_door_positions` is a missing dependency for the deliverable.  

**Untested Possibility**:  
- Could `resolve_door_positions` also depend on `assembled_plan` instead of `wall_axes`? The evidence does not rule this out, as `assembled_plan` was available but not tested as an input.  

**Alternative Explanations**:  
- The failure might have been due to incomplete calibration (e.g., missing `metric_mosaic` from `calibrate_mosaic`), but this is speculative. The trajectory confirms that `resolve_door_positions` was not executed, which directly blocks `door_positions`.  

**Actionable Insight**:  
Always execute `resolve_door_positions` after wall-axis extraction or plan assembly to satisfy the `door_positions` requirement before publishing.
