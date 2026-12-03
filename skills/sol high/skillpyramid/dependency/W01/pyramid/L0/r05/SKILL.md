---
name: dependency-w01-r05
description: |
  Provisional skill: Complete `product-luma` from treated-core stock
---

# Provisional skill: Complete `product-luma` from treated-core stock

When `product-luma` is the target, `finish_work_order` is the specified submission tool, and only `output:treat_core` is supplied, use the verified sequence: `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`. Steps 1–4 produced four new outputs; step 5 accepted the product. The run used four work units and five calls, the recorded minimum. Reuse the supplied treated core; no inspection, calibration, tuning, or packaging was needed.

**What the run establishes:** Each station succeeded with only the supplied treated core and the outputs from preceding steps. Those are the possible prerequisites, not necessarily the required ones. For example, `form_core` did not require a joint output, but whether `activate_joint` could have run before `form_core` is untested. The observed order is safe for this stock; it is not proof that every step must follow that order.

**What remains unresolved:** Acceptance establishes that the final output set sufficed. It does not distinguish outputs checked directly at submission from outputs needed only as processing prerequisites, or show whether the treated core is needed at all—it was present throughout. For different stock or targets, work backward from the applicable acceptance rule, reuse available outputs, and do not guess at missing prerequisites: a repeat or an attempt with a missing input scraps the workpiece.
