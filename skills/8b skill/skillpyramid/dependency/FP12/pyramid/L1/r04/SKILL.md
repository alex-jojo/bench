---
name: dependency-fp12-r04
description: |
  Skill: Mandatory Floor Slabs Construction Before Publication with door position resolution prerequisite
---

### Skill: Mandatory Floor Slabs Construction Before Publication  
**Supported Rule**: The `build_floor_slabs` tool must be executed after `resolve-door-positions` to fulfill the `complete_model` deliverable.  
**Applicability**: This rule applies when the starting inventory lacks `floor_slabs` and the target requires "room floors and walls with door openings."  
**Observations**:  
- Trajectory R04 failed publication despite having `walls_with_openings` but missing `floor_slabs` (not in `starting_stock` or intermediate outputs).  
- The `build_floor_slabs` step was omitted, indicating it is a prerequisite for `complete_model`.  
**Unresolved Case**: If `floor_slabs` were already present in the starting inventory, this rule would not apply. However, the evidence here rules out such a scenario.  
**Alternative Explanation**: The `complete_model` might theoretically be achievable without floor slabs, but the rejection of publication in R04 confirms that floor slabs are explicitly required.  
**Citation**: Trajectory R04 (step 5 publication rejection) validates the necessity of `floor_slabs` for successful delivery.

## Workflow  
1. [reuse skill: resolve-door-positions | when: wall network is ready | provides: door positions for floor slab alignment]  
2. Execute `build_floor_slabs` to create required floor slabs.  
3. Proceed to `publish` after confirming `floor_slabs` are in `available_outputs`.

## Constraints / Guardrails  
- Requires successful completion of `resolve-door-positions` before executing `build_floor_slabs`.  
- Single-use tool; cannot be repeated without voiding the workflow.  
- Assumes `wall_network` and `room_boundaries` are already validated in preceding steps.
