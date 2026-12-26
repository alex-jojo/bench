---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill
## Learning objective
Infer reusable processing and acceptance rules from supplied work-order histories while enforcing explicit dependencies to avoid publication failures.
```
Key Rules:
1. Structural sequencing: weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs (room boundaries required for slabs)
2. Wall openings pipeline: extrude_walls (wall_solids) → resolve_door_positions (door_positions) → cut_openings (walls_with_openings)
3. Publication guardrails: 
   - 'complete_model' requires both floor_slabs and walls_with_openings in available_outputs
   - cut_openings cannot execute without prior wall_solids and door_positions
   - trace_rooms must complete before build_floor_slabs
```
