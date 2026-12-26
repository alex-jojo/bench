---
name: dependency-fp08-r15
description: |
  Skill: **Build Floor Slabs After Extruding Walls**
---

### Skill: **Build Floor Slabs After Extruding Walls**
- **Supported Rule**: To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** `extrude_walls` to generate the required `floor_slabs` output. This is inferred from the trajectory's failure to include this step, which left `floor_slabs` absent from the inventory at submission.
- **Applicability**: Valid when `wall_solids` (produced by `extrude_walls`) are present and `floor_slabs` are not yet in the inventory. This step is critical for the `publish` tool to succeed, as the target output `floor_slabs` is explicitly required.
- **Unresolved Case**: The trajectory did not test whether `floor_slabs` could be derived from other tools (e.g., `wall_network` or `room_boundaries`). However, the evidence rules out alternative pathways since no such tool produces `floor_slabs` in the provided context.
- **Citation**: Trajectory `R15` (step 1–5) demonstrates that omitting `build_floor_slabs` led to a publication rejection, confirming its necessity.
