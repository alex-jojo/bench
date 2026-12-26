---
name: dependency-fp06-r16
description: |
  Assemble complete model using wall preparation sequence and final steps
---

### Complete Model Assembly

**Purpose**  
Generate a complete architectural model by combining foundational wall preparation with final assembly steps.

**When to Use**  
When the target requires a fully assembled model with walls, openings, and floor slabs, and the inventory includes `assembled_plan` and `metric_mosaic`.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. [reuse skill: wall-preparation-sequence | when: wall axes and intersections are available | provides: walls_with_openings, wall_network]  
2. **Trace Rooms**: Use `trace_rooms` to identify room boundaries.  
3. **Build Floor Slabs**: Execute `build_floor_slabs` to create floor slabs.  
4. **Publish**: Finalize the model with `publish` when all artifacts are available.  

**Verification**  
Confirm the presence of `walls_with_openings`, `room_boundaries`, and `floor_slabs` in the inventory before publishing.

**Constraints / Guardrails**  
- Must execute `wall-preparation-sequence` first to ensure all wall-related outputs are available.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot repeat steps after completion due to single-use processing rules.  

**Output**  
- `complete_model` (via `publish`)  
- `room_boundaries`  
- `floor_slabs`  
- `walls_with_openings`  
- `wall_network`
