---
name: dependency-w01-r19
description: |
  Provisional skill: Plan from stock and submit only when ready
---

## Provisional skill: Plan from stock and submit only when ready

- **Reuse supplied outputs.** For a local order, work backward from the named output; for a product or delivery order, work backward from its acceptance requirements. Run only missing operations, once each, after their inputs are available. Use the specified submission tool. Skip inspection when stock and processing feedback already establish the state.
- **Use the observed sequence without mistaking it for a dependency chain.** With only `activate_joint` supplied, steps 1–5 successfully ran `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit`. This rules out `form_core` as a prerequisite for `treat_core` in that state; the reverse order was not tested. Each success rules out a need for outputs still absent at that step, but does not prove that every output already present was required. In particular, the run does not establish which operations can be reordered or whether the supplied activated joint was a prerequisite.
- **Assembly was not enough for `product-nova`.** Step 6 used the specified `finish_work_order`, which rejected the product and ended the order without scrapping it. The terminal report credited five of six new required outputs and gave a seven-call minimum, including submission. With `activate_joint` supplied, that leaves exactly one of `tune_unit` or `package_unit` to produce in a minimum completion. Neither was tested: either remains possible, but the evidence rules out needing both for this recorded order. Do not submit at assembly or assume which remaining station is required.
