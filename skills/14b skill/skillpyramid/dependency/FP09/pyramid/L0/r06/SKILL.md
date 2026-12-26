---
name: dependency-fp09-r06
description: |
  Provisional Skill: Room Floor Slab Delivery Workflow
---

### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules:**
- To deliver `floor_slabs`, **room_boundaries** must be inferred via `trace_rooms` before invoking `build_floor_slabs`.
- The trajectory shows that attempting `publish` without `floor_slabs` (due to unexecuted `trace_rooms` → `room_boundaries` → `build_floor_slabs`) results in **publication rejection** (observed in step 4 of R06).

**Untested Possibility:**
- Whether `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` could generate alternative room boundary data to bypass `trace_rooms`. (Not ruled out by evidence.)

**Evidence-Ruled-Out Cases:**
- Direct publication without `floor_slabs` is invalid (step 4 outcome).
- Reusing incomplete `assembled_plan` (from `stitch_sheets`) without room boundary data cannot satisfy deliverable requirements.

**Alternative Explanations Preserved:**
- If `trace_rooms` depends on uncalibrated sheets or missing `wall_network`, but this is not confirmed here. The current failure likely stems from skipping `trace_rooms` entirely.
