---
name: dependency-fp12-r08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
This skill identifies failures in producing the required deliverable `floor_slabs` when critical tools like `build_floor_slabs` are unexecuted, ensuring adherence to workflow constraints.

## Purpose
This skill identifies failures in producing the required deliverable `floor_slabs` when critical tools like `build_floor_slabs` are unexecuted, ensuring adherence to workflow constraints.

## When to Use
When the required output `floor_slabs` is missing from the confirmed inventory, and no alternative pathways exist to generate it.

## Inputs / Expected Context
- `wall_footprints` and `room_boundaries` from prior steps
- `wall_network` from `weld_endpoints`
- `split_axes` from `split_intersections`
- `wall_axes` from `extract_wall_axes`

## Workflow
[reuse skill: resolve-door-positions | when: wall_axes and room_boundaries are available | provides: door_positions]  
1. Validate that `door_positions` are generated via the shared tool for door placement.  
2. Confirm that `floor_slabs` are not in the confirmed inventory.  
3. Reject the `publish` action due to missing deliverable.  

## Verification
- Check that `floor_slabs` are absent from the confirmed outputs.  
- Ensure `publish` is only triggered when all required artifacts (including `floor_slabs`) are confirmed.  

## Constraints / Guardrails
- No alternative tools can replace `build_floor_slabs` in this context.  
- The workflow strictly follows the trajectory’s validated steps.  

## Output
A confirmation of the failure to produce `floor_slabs` and rejection of the `publish` action due to missing deliverable.
