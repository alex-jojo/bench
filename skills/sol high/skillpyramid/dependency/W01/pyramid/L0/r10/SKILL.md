---
name: dependency-w01-r10
description: |
  Provisional skill: Plan `product-nova` from available outputs
---

## Provisional skill: Plan `product-nova` from available outputs

For a `product-nova` order from blank stock, reuse the verified minimum-call sequence: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `finish_work_order`. Steps 1–7 each produced their named output; step 8 accepted the product. The terminal report confirms seven newly required outputs, seven work units spent, and eight calls, the minimum. `package_unit` was absent throughout, ruling it out as a requirement for this acceptance or a prerequisite for any of these seven operations.

Treat the sequence as a verified order, not a dependency chain. Step 1 establishes that `treat_core` needs no listed processing output from blank stock. More generally, no step required an output first produced later. The reverse is untested: step 2 may require `treat_core` or be independent of it, and step 4 may require `activate_joint` or simply have followed it. The trace does not identify the exact input sets or distinguish direct acceptance requirements from outputs needed only as prerequisites.

For future orders, start from `starting_stock`, reuse available outputs, and perform only missing operations needed for the stated target and its prerequisites. Reorder only when the prerequisites are known to be satisfied; do not probe by processing, since missing inputs or repeated operations scrap the workpiece. Use the order’s specified submission tool. Do not carry the full `product-nova` sequence over to local or delivery orders without evidence that their targets require it.
