---
name: dependency-w02-r20
description: |
  Provisional Skill: Packaging Required for Delivery (using shared prerequisite validation)
---

### Provisional Skill: Packaging Required for Delivery

**Observed Rules & Dependencies:**
- The trajectory completed `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, and `tune_unit`, but delivery failed (`publication_rejected`).
- The `deliver` tool was invoked after these steps, but the workpiece lacked `output:package_unit` (not produced in the trajectory).
- The acceptance rule for delivery likely requires **all outputs** in a fixed set, which includes `output:package_unit` (implied by the failure to deliver without it).

**Applicability:**
- **Required Input:** `output:package_unit` must be generated before delivery.
- **Untested Possibility:** The acceptance rule might also require `output:calibrate_bench` or `output:tune_unit` to be used in a downstream step (e.g., packaging). However, the evidence **rules out** delivery without `output:package_unit`, as the attempt failed despite completing other steps.

**Unresolved Cases:**
- The exact acceptance rule for delivery is not explicitly stated, but the failure after step 7 implies `output:package_unit` is missing. Alternative explanations (e.g., incomplete calibration or tuning) are not confirmed by the observations.

## Workflow
1. [reuse skill: validate-prerequisites | when: before deliver tool execution | provides: prerequisite validation for delivery]
2. If validation confirms `output:package_unit` is available:
   - Proceed to execute `deliver` tool
3. If validation fails (missing `output:package_unit`):
   - Fail delivery attempt with "missing_processing_prerequisite" error

## Verification
Confirm that the `validate-prerequisites` reuse reference checks for `output:package_unit` availability before delivery. Use `inspect` to verify output availability post-validation.

## Constraints / Guardrails
- Cannot be used for delivery attempts without prior packaging validation
- Must be executed after all packaging-dependent operations (e.g., `tune_unit`)
- Repeating this validation after a tool has already failed will not recover the workpiece

## Output
Confirmation that `output:package_unit` is present, enabling safe delivery tool execution without scrapping the workpiece
