---
name: dependency-w08-r18
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow

**Established Rules:**
- **Required Processing Steps:** The trajectory confirms that `treat_core`, `form_core`, `shape_joint`, `assemble_unit`, and `calibrate_bench` are necessary intermediate steps for producing a product-nova. These steps were completed in sequence without irreversible failure, as evidenced by the incremental addition of outputs and consistent resource consumption.
- **Submission Context:** The `finish_work_order` tool was used to submit the product, but the terminal observation shows the submission was rejected (`publication_rejected`). This indicates that the required acceptance conditions for `product-nova` were not fully satisfied despite completing 5 of 6 required outputs (per `new_required_outputs_total`).

**Unresolved Cases:**
- **Missing Output:** The trajectory shows 5 completed required outputs (`output:treat_core`, `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`), but the acceptance rule likely requires a sixth output. Candidates include `output:package_unit` or `output:tune_unit`, as these tools were unused and might be required for final qualification. This is **untested** in this instance.
- **Order Dependency:** The evidence does not rule out the possibility that the missing output depends on a specific order of operations (e.g., `tune_unit` before `calibrate_bench`). Reordering independent steps (e.g., `package_unit` earlier) could be an alternative explanation for failure.

**Constraints:**
- **Irreversible Failure Avoidance:** Repeating any completed operation (e.g., `treat_core` again) would scrap the workpiece. The skill emphasizes reusing existing outputs (e.g., `output:activate_joint` from starting stock) to avoid redundant processing.
- **Resource Efficiency:** The trajectory used 6 calls but failed due to incomplete acceptance criteria. Future tasks should prioritize completing all required outputs (including untested candidates) before submission.
