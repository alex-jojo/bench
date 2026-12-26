---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Critical Rules:**
1. **cut_openings** requires confirmed **wall_solids** (from extrude_walls) and **door_positions** (from resolve_door_positions) in available_outputs. These must be explicitly verified before execution.
2. **build_floor_slabs** may only execute after **trace_rooms** successfully produces **room_boundaries**, which itself depends on completed **build_wall_footprints** or **weld_endpoints**.
3. **publish** is blocked unless **inspect** confirms presence of all deliverable prerequisites, including **walls_with_openings** (requiring wall_solids + door_positions) and **floor_slabs** (requiring room_boundaries).
4. **resolve_door_positions** must be explicitly executed before publication, with **wall_solids** as input, to ensure **door_positions** exists in available_outputs.
5. All deliverable submissions require explicit inventory inspection via **inspect** to validate dependency trees, preventing missing artifacts from incomplete processing chains.