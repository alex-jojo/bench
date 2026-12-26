---
name: dependency-w05-r15
description: |
  Provisional Skill: Calibrate Bench Prerequisites
---

### Provisional Skill: Calibrate Bench Prerequisites

**Observations:**
- The trajectory attempted to produce `output:calibrate_bench` after completing `activate_joint`, `shape_joint`, and `treat_core`, but this failed due to a **missing processing prerequisite** for `calibrate_bench`.
- The error occurred at step 4, with `work_order_ended: true` and `terminal_cause: "missing_processing_prerequisite"`.
- The `calibrate_bench` tool was executed after other steps, but its failure suggests it requires **unmet dependencies** (e.g., specific prior outputs, unaltered fixture state, or direct access to initial stock).

**Supported Rules:**
- **`calibrate_bench` must be executed before other operations** that might alter the fixture's state (e.g., `activate_joint`, `shape_joint`, `treat_core`). The failure implies these steps interfered with calibration.
- The **starting_stock** (unprocessed fixture) is a required input for `calibrate_bench`, which was not explicitly used in the trajectory. Subsequent steps likely invalidated the fixture state required for calibration.

**Unresolved Cases:**
- **Untested possibility:** `calibrate_bench` might require the fixture to be in a raw state (no prior processing). If executed first, it might succeed.
- **Evidence rules out:** Running `calibrate_bench` after other operations (e.g., `treat_core`) is invalid, as this sequence caused irreversible failure.

**Alternative Explanations:**
- The `calibrate_bench` tool might require **direct access to the unprocessed fixture** (starting_stock), which was overwritten by intermediate steps (`activate_joint`, `shape_joint`, `treat_core`). Reordering to run `calibrate_bench` first could resolve the issue.
