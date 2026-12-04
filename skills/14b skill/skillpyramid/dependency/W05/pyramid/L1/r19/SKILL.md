---
name: dependency-w05-r19
description: |
  Provisional Skill: Product-Vela Assembly Workflow with Prerequisite Validation
---

### Provisional Skill: Product-Vela Assembly Workflow with Prerequisite Validation

**Established Rules:**
- The `treat_core`, `form_core`, `shape_joint`, and `assemble_unit` operations are required steps in the product-vela workflow. Their completion produces intermediate outputs (`output:treat_core`, `output:form_core`, `output:shape_joint`, `output:assemble_unit`) that are necessary but not sufficient for product acceptance.
- The `finish_work_order` tool cannot be used successfully without meeting all product-vela acceptance criteria, which are not fully satisfied by the completed steps alone.

**Observations:**
- The trajectory completed 4/5 steps before submission, but the final `finish_work_order` attempt failed with a `publication_rejected` status. This indicates that the required output `product-vela` was not fully realized.
- The starting stock included `output:activate_joint`, but no other outputs were present initially. The steps taken reused this stock and added new outputs incrementally.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** The missing required output(s) for `product-vela` might involve additional processing (e.g., `tune_unit`, `package_unit`, or `calibrate_bench`) or a specific sequence/order of operations not yet validated.
- **Ruled Out:** The current set of completed operations (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`) alone is insufficient to meet the product-vela acceptance rule. This is confirmed by the failed submission attempt, which occurred after all these steps were completed.

**Alternative Explanations:**
- The acceptance rule for `product-vela` might require a combination of outputs not yet produced (e.g., `output:tune_unit` or `output:package_unit`).
- An `inspect` step might have been required before submission to verify compliance with acceptance rules, which was not performed in this trajectory.

[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]

## Workflow
1. **Validate prerequisites** using [reuse skill: core-formation-prerequisite-validation] before executing any core operation (e.g., `treat_core`, `form_core`, `shape_joint`, `assemble_unit`).
2. **Execute** `treat_core` to produce `output:treat_core`.
3. **Execute** `form_core` to produce `output:form_core`.
4. **Execute** `shape_joint` to produce `output:shape_joint`.
5. **Execute** `assemble_unit` to produce `output:assemble_unit`.
6. **Attempt submission** using `finish_work_order` only after all required outputs are confirmed via `inspect`.

## Verification
- Confirm that all required inputs for each core operation are validated via [reuse skill: core-formation-prerequisite-validation] before execution.
- Ensure no `missing_processing_prerequisite` errors are reported during validation.
- Verify that the validation step completes successfully before proceeding to the target operation.
- Confirm that `inspect` is used before final submission to verify compliance with acceptance rules.
