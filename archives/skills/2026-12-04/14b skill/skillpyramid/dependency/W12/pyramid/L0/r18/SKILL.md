---
name: dependency-w12-r18
description: |
  Provisional Skill: Product-orion Assembly Workflow
---

### Provisional Skill: Product-orion Assembly Workflow

**Established Rules from Observations:**
- The `finish_work_order` submission failed despite completing 5 processing steps (`treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`) and accumulating 5/6 required outputs (missing `assemble_unit`/`package_unit`).
- The `product-orion` target requires all outputs in its acceptance rule, which includes at least `assemble_unit` and `package_unit` (not executed in this trajectory).
- Starting stock already included `output:activate_joint`, but this alone was insufficient for acceptance.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out:** The partial workflow (treat_core → shape_joint → calibrate_bench → tune_unit → form_core) is **not sufficient** for product-orion acceptance (confirmed by `publication_rejected` terminal state).
- **Untested:** Whether adding `assemble_unit` and `package_unit` to the workflow would satisfy acceptance rules (requires further testing).

**Alternative Explanations Preserved:**
- The acceptance rule might require a different sequence of operations (e.g., `calibrate_bench` before `treat_core`).
- The `product-orion` target might require additional outputs beyond those explicitly listed in the trajectory (e.g., `output:tune_unit` might have failed silently).

**Actionable Insight:**
To meet the `product-orion` target, the workflow must include `assemble_unit` and `package_unit` after `form_core`, with all intermediate outputs validated via `inspect` before submission.
