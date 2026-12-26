---
name: dependency-w07-r07
description: |
  Provisional Skill: Product-Nova Assembly Sequence
---

### Provisional Skill: Product-Nova Assembly Sequence

**Supported Rules & Observations:**
- **Required Operations:** The trajectory confirms that `activate_joint`, `shape_joint`, `assemble_unit`, and `tune_unit` are necessary steps to produce a qualified `product-nova` (as evidenced by successful submission via `finish_work_order` after these steps).
- **Starting Stock:** The workpiece already included `output:form_core` and `output:treat_core`, so core-forming and treatment were not required here.
- **Acceptance Conditions:** The product-nova target is met when all four operations (`activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`) are completed, as this sequence directly preceded successful submission.

**Applicability:**
- This sequence applies to work orders targeting `product-nova` where starting stock includes pre-formed and treated cores.
- Independent operations like `calibrate_bench` or `package_unit` were not required in this instance but are not ruled out for other product variants or contexts.

**Unresolved Cases:**
- **Untested Possibilities:** Whether alternative sequences (e.g., reordering steps, adding calibration) could also satisfy product-nova acceptance rules.
- **Alternative Explanations:** The absence of `calibrate_bench` or `package_unit` in this case does not confirm they are universally unnecessary—only that they were not required for this specific product-nova instance.
