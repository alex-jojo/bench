---
name: dependency-w09-r19
description: |
  Provisional Skill: Product-Vela Assembly Workflow
---

### Provisional Skill: Product-Vela Assembly Workflow

**Supported Rules:**
- **Core Preparation:** `form_core` must precede `treat_core` (observed in step 1, with `output:form_core` and `output:treat_core` available after processing).
- **Joint Workflow:** `shape_joint` → `activate_joint` (observed in steps 4 and 2, with `output:shape_joint` and `output:activate_joint` available in sequence).
- **Assembly Dependency:** `assemble_unit` requires prior completion of `form_core`, `treat_core`, and `shape_joint` (observed in step 3, where all three outputs were available).

**Applicability:**
- To qualify `product-vela`, the acceptance rule likely requires **all outputs** from `form_core`, `treat_core`, `assemble_unit`, and **one additional untested output** (e.g., `package_unit` or `tune_unit`). The trajectory completed 2/3 required outputs (`form_core`, `treat_core`, `assemble_unit`), but submission failed, indicating a missing prerequisite.

**Unresolved Cases:**
- **Untested Possibility:** The acceptance rule may require `package_unit` (not executed in this trajectory) or another untested tool (e.g., `tune_unit`).
- **Evidence-Ruled-Out:** The current workflow (steps 1–4) is insufficient for `product-vela` acceptance, as `finish_work_order` failed despite completing `assemble_unit`.

**Alternative Explanations:**
- The missing output could be `package_unit` (not executed) or a different tool (e.g., `calibrate_bench` or `tune_unit`).
- The order of operations may need adjustment (e.g., `activate_joint` before `assemble_unit`). 

**Preserved Constraints:**
- Reuse of `output:treat_core` (already present in starting_stock) is valid.
- Repeating steps (e.g., `form_core` again) would scrap the workpiece.
