

```markdown
# Standalone Skill: Comprehensive Processing for Product-Delivery Acceptance

## Application Procedure
1. **Determine Target Type**:
   - If the target is a **single output** (e.g., `output:treat_core`), directly process it using its dedicated tool (`treat_core`) and submit via `finish_work_order`.
   - If the target is a **product/delivery order** (e.g., `product-nova`, `deliver`), proceed to step 2.

2. **Verify Starting Stock**:
   - Confirm which outputs are pre-available (e.g., `form_core`, `treat_core`, `activate_joint`).
   - If `form_core` is missing, process `treat_core` first (as it is a prerequisite for `form_core`).

3. **Process in Required Sequence**:
   - **Core Formation**: Execute `form_core` (requires `activate_joint` and `calibrate_bench`).
   - **Joint Preparation**: Process `activate_joint` → `shape_joint` (both required for `assemble_unit`).
   - **Assembly**: Run `assemble_unit` (requires `shape_joint` and `form_core`).
   - **Calibration & Tuning**: Execute `calibrate_bench` → `tune_unit` (both required for `package_unit`).
   - **Packaging**: Run `package_unit` (final prerequisite for delivery).

4. **Inspect After Each Step**:
   - Use `inspect` to confirm output availability and track completed operations.
   - Skip inspection if the trajectory confirms no prerequisites are missing (e.g., `treat_core` in starting stock).

5. **Submit Final Output**:
   - Use `finish_work_order` only **after all required outputs** (`assemble_unit`, `tune_unit`, `package_unit`, etc.) are available.
   - For delivery orders, ensure `package_unit` is completed before using `deliver`.

---

## Conditional Rules
- **Single-Output Targets**:
  - Directly process the tool (e.g., `treat_core`) if no prerequisites are listed.
  - Confirm via `inspect` before submission to avoid "publication_rejected" errors.

- **Product-Delivery Orders**:
  - **Mandatory Steps**:
    - `form_core` → `assemble_unit` → `package_unit` (sequence enforced by failure cases).
    - `activate_joint` → `shape_joint` (prerequisite for `assemble_unit`).
    - `calibrate_bench` → `tune_unit` (prerequisite for `package_unit`).
  - **Starting Stock**:
    - If `form_core` or `treat_core` are pre-present, skip their tools.
    - If `calibrate_bench` is missing, process it before `form_core`.

- **Prerequisite Failures**:
  - If `shape_joint` is missing, `assemble_unit` will fail with `missing_processing_prerequisite`.
  - If `package_unit` is missing, `deliver` will fail (as observed in multiple trajectories).

---

## Unresolved Cases
1. **Alternative Orderings**:
   - Could `calibrate_bench` precede `form_core`? The evidence does not confirm this, but the observed trajectory prioritizes core formation first.
   - Could `tune_unit` be omitted? No—its absence causes `package_unit` to fail.

2. **Unverified Dependencies**:
   - `form_core` may require `calibrate_bench` or `treat_core` (both pre-present in starting stock).
   - `assemble_unit` may implicitly require `tune_unit` or `package_unit` (not tested in this instance).

3. **Generalization Limits**:
   - This skill applies **only to this instance**. For example, if `treat_core` were absent, `form_core` would fail.
   - The "always" rule for `package_unit` is unproven; it may be optional in other configurations.

---

## Key Constraints
- **No Repeats**: Reusing a completed operation (e.g., reprocessing `form_core`) scraps the workpiece.
- **No Partial Submissions**: Submit only when all required outputs (e.g., `assemble_unit`, `package_unit`) are available.
- **Tool-Specific Rules**: 
  - `treat_core` and `form_core` are prerequisites for `assemble_unit`.
  - `shape_joint` is required for `assemble_unit` (confirmed by failure cases).

---

## Observations from Trajectories
- **Minimum Calls**: The optimal path uses 5–7 steps (`form_core` → `assemble_unit` → `package_unit` etc.) + 1 submission.
- **Resource Management**: Work units are not a limiting factor in this instance.
- **Submission Validation**: `finish_work_order` and `deliver` require all outputs in the acceptance rule (e.g., `package_unit` for delivery).

``` 

This skill synthesizes all 20 source rules into a single, executable framework, prioritizing the observed sequence of steps, prerequisite dependencies, and submission conditions while clearly noting unresolved ambiguities. It ensures the agent follows the correct order, avoids partial submissions, and handles both single-output and product-delivery targets.