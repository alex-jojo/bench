---
name: dependency-w07-r19
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow

**Established Rules from Observations:**
- **Required Sequence:** `treat_core → form_core → activate_joint → shape_joint → assemble_unit` must be completed in order to generate intermediate outputs for product-nova.
- **Critical Missing Step:** The trajectory failed at `finish_work_order` due to `publication_rejected`, indicating **package_unit** (producing `output:package_unit`) was not executed. This step is likely required for product-nova acceptance, as `assemble_unit` alone does not satisfy the target.
- **Irrelevant Operation:** `calibrate_bench` (step 6) was completed but does not contribute to product-nova acceptance, as its output (`output:calibrate_bench`) was not part of the final submission.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out:** `calibrate_bench` is unnecessary for product-nova (evidence: its output was unused in the failed submission).
- **Untested:** Whether `tune_unit` (producing `output:tune_unit`) is required for product-nova, as it was not attempted in this trajectory.

**Alternative Explanations Preserved:**
- The acceptance rule for product-nova might require **all** outputs from `form_core`, `treat_core`, `shape_joint`, `assemble_unit`, and `package_unit` (inferred from the failed submission).
- The `finish_work_order` tool was correctly selected per the work order's submission tool specification, but the missing `package_unit` step caused rejection.

**Actionable Insight:**  
To qualify product-nova, **package_unit** must follow `assemble_unit` in the workflow. Reordering steps to prioritize packaging over calibration (e.g., `assemble_unit → package_unit → finish_work_order`) is recommended for future attempts.
