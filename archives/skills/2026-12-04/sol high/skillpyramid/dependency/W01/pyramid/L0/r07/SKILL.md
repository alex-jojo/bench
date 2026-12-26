---
name: dependency-w01-r07
description: |
  Provisional skill: Complete `product-nova` without reprocessing stock
---

## Provisional skill: Complete `product-nova` without reprocessing stock

For the recorded `product-nova` order, with `form_core`, `calibrate_bench`, and `treat_core` outputs already supplied, use the verified sequence: `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `finish_work_order`. Steps 1–4 produced the four missing required outputs, and step 5 accepted the product. The terminal report confirmed the minimum of **five calls and four work units**. Neither inspection nor packaging was needed.

**Distinguish prerequisites from observed order.** Step 1 succeeded without a shaped joint, ruling out `shape_joint` as a prerequisite for `activate_joint` in this instance. Step 2 ran with activation already present, so shaping might require activation or might be independent of it; the reverse order was not tested. Likewise, steps 3–4 establish that assembly and tuning could run with the outputs then available, not that every available output was required. Acceptance without `package_unit` rules out packaging for this product target, not for other targets. The run does not identify which stocked outputs were direct acceptance requirements or how to produce them if absent.

**For future orders**, start from the stated target and stock. For a local order, aim for the named output and its missing prerequisites; for a product or delivery order, cover its own acceptance requirements. Reuse available outputs, reorder only operations known to be independent, and use the specified submission tool. Never probe a dependency by processing with a possibly missing input or by repeating completed processing: either can scrap the workpiece.
