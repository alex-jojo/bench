---
name: dependency-w01-r12
description: |
  Provisional skill: Plan from supplied outputs, not station names
---

## Provisional skill: Plan from supplied outputs, not station names

For a local `output:shape_joint` order with `output:treat_core` already supplied, the recorded minimum is **three calls**: one prerequisite operation, `shape_joint`, then `finish_work_order`. Reuse the treated core as supplied. The trace establishes the length of the route, not which prerequisite operation to run.

- **Legal does not mean required.** `calibrate_bench` succeeded with only treated core in stock (step 1). Inspection confirmed those two outputs and only calibration completed on this order (step 2). `form_core` then succeeded with treated core and calibration available (step 3). This does not show that forming requires calibration or that either station requires treated core.
- **Ruled out for this stock:** Treated core, calibration, and formed core together were insufficient for `shape_joint`; the attempt permanently scrapped the piece for a missing prerequisite (step 4). Neither calibration nor forming can fill the sole prerequisite slot in the three-call route. The missing output’s identity and whether shaping needs treated core remain untested.

Use confirmed prerequisites rather than trial calls: inspection reports stock and completed operations, but a wrong processing attempt ends the order. Submit the named local output once available. This failed local order establishes no product or delivery acceptance rule.
