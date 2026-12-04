---
name: dependency-w09-r18
description: |
  Provisional Skill: Product-Luma Assembly Workflow
---

### Provisional Skill: Product-Luma Assembly Workflow

**Supported Rules:**
- **Required Outputs for Product-Luma:** The qualified product-luma requires at least `output:form_core`, `output:assemble_unit`, and `output:package_unit` to satisfy acceptance rules. This is inferred from the failed submission after completing `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core` (but not `assemble_unit` or `package_unit`).
- **Processing Dependencies:** `form_core` must precede `assemble_unit` and `package_unit`, as core formation is a prerequisite for assembly and packaging. The trajectory shows `form_core` was completed before the failed submission, aligning with this dependency.

**Applicability:**
- If the workpiece lacks `assemble_unit` or `package_unit` at submission, the product-luma target will be rejected. The evidence confirms this: the submission after step 4 (missing these outputs) was rejected, while `form_core` alone was insufficient.

**Unresolved Cases:**
- **Untested Possibility:** Whether `output:tune_unit` or `output:calibrate_bench` are also required for product-luma acceptance. The trajectory includes `calibrate_bench` but does not confirm its necessity, as the failure occurred after incomplete assembly/packaging.
- **Alternative Explanations:** The rejection could theoretically stem from missing `output:treat_core` or `output:shape_joint` if they were required, but the trajectory shows both were present at submission. Thus, these are ruled out by the evidence.

**Actionable Insight:**  
To qualify product-luma, ensure `assemble_unit` and `package_unit` are completed after `form_core`. Reordering independent operations (e.g., `calibrate_bench`) is permissible but does not substitute for missing required outputs.
