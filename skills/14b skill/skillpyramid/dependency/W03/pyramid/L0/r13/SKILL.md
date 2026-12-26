---
name: dependency-w03-r13
description: |
  Provisional Skill: Assembly-Station Output Production
---

### Provisional Skill: Assembly-Station Output Production

**Established Rules:**
- To produce `output:assemble_unit`, the `form_core` operation must be completed before `treat_core` and `assemble_unit`. The trajectory shows that skipping `form_core` led to a `missing_processing_prerequisite` error during `assemble_unit`, despite completing `treat_core` and other steps.

**Observations:**
- The failure at step 6 (`assemble_unit`) was caused by an unmet prerequisite. The available outputs at that step included `output:treat_core`, `output:calibrate_bench`, and `output:shape_joint`, but not `output:form_core`. This suggests `form_core` is a required input for `assemble_unit` or its dependencies.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled out:** The assumption that `treat_core` alone satisfies prerequisites for `assemble_unit` is invalid. The error confirms `form_core` (or its outputs) is required.
- **Untested:** Whether other operations (e.g., `package_unit`, `tune_unit`) are prerequisites for `assemble_unit` remains unverified, as they were executed but not confirmed as dependencies.

**Alternative Explanations:**
- The `form_core` output might be implicitly required by `treat_core`, which was executed but failed to satisfy `assemble_unit`'s needs. Alternatively, `form_core` could be a direct prerequisite for `assemble_unit`.

**Actionable Insight:**
- Prioritize `form_core` before `treat_core` and `assemble_unit` to avoid irreversible failure. Reuse completed outputs like `calibrate_bench` and `shape_joint` where applicable.
