---
name: dependency-w01-r04
description: |
  Provisional skill: Complete a local shaped-joint order from supplied stock
---

# Provisional skill: Complete a local shaped-joint order from supplied stock

When the local target is `output:shape_joint` and `starting_stock` already supplies `output:activate_joint`, call `shape_joint` once, then submit with `finish_work_order`. Reuse the supplied output rather than rerunning activation. Skip inspection when the stated stock and processing feedback already establish readiness.

**Evidence:** Step 1 confirmed activation was the only available output and no operations had run on this order. Step 2 successfully added `output:shape_joint` using one work unit. Step 3 confirmed shaping was the only operation performed, and step 4 accepted the local submission. The terminal report gives a two-call minimum; the two inspections made the successful run four calls.

**Limits:** Activated stock alone was sufficient to run shaping under the recorded conditions, ruling out any additional listed output as a prerequisite in that state. Shaping without activated stock was not tested: activation might be required, or shaping might have no prerequisite. The record does not establish how to produce activation, the dependencies of other stations, or product and delivery acceptance rules. For other orders, follow the stated target and submission tool, and run only missing operations whose prerequisites are available.
