---
name: dependency-w01-r18
description: |
  Provisional skill: Plan `product-luma` from supplied outputs
---

## Provisional skill: Plan `product-luma` from supplied outputs

Reuse `starting_stock` and produce only the outputs missing for the stated goal. A local order needs its named output; a product or delivery order needs its full acceptance set. Use the specified submission tool only when that set is complete. Don’t probe prerequisites by processing: a repeat or a missing input can scrap the workpiece.

- **Supported order with an activated joint already stocked:** Step 1 completed `treat_core` with only `activate_joint` available, so forming is not a prerequisite for treatment. Step 2 completed `shape_joint` with the activated joint and treated core available. This establishes a legal order, not that shaping requires treatment or that either step requires the stocked joint. Step 4 completed `form_core` after calibration. The reported optimum rules out calibration as a required input here, so the fixed-input rules support forming immediately after steps 1–2, though that shorter sequence was not run.
- **Acceptance is separate from processing success:** Steps 1, 2, and 4 supplied three of four missing required outputs. Calibration succeeded at step 3 but added no required progress. The five-call minimum leaves room for exactly four processing calls and `finish_work_order`, so calibration is unnecessary for this order. Step 5 used the specified tool but was rejected and ended the order without scrapping it. Matching the minimum call count did not make the product qualify.
- **Still unresolved:** The fourth missing output is one of `assemble_unit`, `package_unit`, or `tune_unit`; none was tried, so the trace does not identify which one or its exact inputs. It also does not establish the inputs to `activate_joint` or whether its stocked output is itself an acceptance requirement. Don’t turn the observed order into a mandatory chain or carry the calibration exclusion over to other goals.
