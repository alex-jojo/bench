---
name: dependency-w01-r09
description: |
  Product Nova: reuse stock and follow the verified route
---

# Product Nova: reuse stock and follow the verified route

For a `product-nova` order with **only `output:treat_core` supplied**, the verified minimum is **six work units and seven calls**:

`form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `finish_work_order`

Steps 1–6 each added its named output; step 7 accepted the product, and the terminal report confirmed all six new outputs were needed and the route was optimal. Reuse the treated core: it does **not** substitute for `output:form_core` on this order. No treatment, packaging, inspection, or `deliver` call was needed.

**What the order proves:** Activation succeeded before shaping (steps 2–3), and assembly succeeded before calibration (steps 4–5), ruling out shaping as an activation prerequisite and calibration as an assembly prerequisite in this state. The reverse orders were not tested. Tuning was required for acceptance: omitting the last processing step would leave every other output in place and contradict the seven-call minimum. The trace does not identify which other outputs are checked directly versus needed as processing inputs, or whether treated stock was itself required.

**For other starting stock or targets:** Plan from the outputs actually present and preserve all known prerequisites. Do not turn the successful sequence into a mandatory dependency chain or assume that Nova’s recipe applies to a local or delivery order. Run only missing required processing, never repeat an operation or probe with a missing input, and use the order’s specified submission tool.
