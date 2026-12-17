

```markdown
# Skill: W08 Work Order Execution Protocol

## Application Procedure
1. **Initial Inspection**: Use `inspect` to verify available outputs and starting_stock. Confirm presence of `output:treat_core`, `output:activate_joint`, `output:form_core` (if required), and `output:shape_joint` (if required).
2. **Direct Processing for Target Outputs**:
   - If the target is `output:treat_core` and `output:treat_core` is in starting_stock, submit via `finish_work_order`.
   - If the target is `output:form_core` and `output:treat_core` is in starting_stock, execute `form_core` directly.
   - If the target is `output:assemble_unit`, ensure `output:form_core`, `output:shape_joint`, and `output:activate_joint` are available. Execute `assemble_unit`.
3. **Sequential Processing for Complex Targets**:
   - For `output:calibrate_bench`, ensure `output:shape_joint` and `output:assemble_unit` are available. Execute `calibrate_bench`.
   - For `output:tune_unit`, ensure `output:calibrate_bench` is available. Execute `tune_unit`.
   - For `output:package_unit`, ensure `output:assemble_unit`, `output:calibrate_bench`, and `output:tune_unit` are available. Execute `package_unit`.
4. **Submission**:
   - For local orders, use `finish_work_order` after completing the target output.
   - For delivery orders, ensure all outputs in the acceptance rule are available, then use `deliver`.

## Conditional Rules
- **Direct Tool Activation**:
  - If `output:treat_core` is in starting_stock, skip processing and submit via `finish_work_order`.
  - If `output:form_core` is required and `output:treat_core` is in starting_stock, execute `form_core` directly.
- **Prerequisite Dependencies**:
  - `assemble_unit` requires `output:form_core`, `output:shape_joint`, and `output:activate_joint`.
  - `calibrate_bench` requires `output:shape_joint` and `output:assemble_unit`.
  - `tune_unit` requires `output:calibrate_bench`.
  - `package_unit` requires `output:assemble_unit`, `output:calibrate_bench`, and `output:tune_unit`.
- **Submission Validity**:
  - Use `finish_work_order` for local orders or targets requiring all outputs in the acceptance rule.
  - Use `deliver` only if the acceptance rule explicitly includes delivery-specific outputs (e.g., `package_unit`).

## Unresolved Cases
- **Ambiguity in Core Formation**: While `form_core` requires `output:treat_core` (confirmed), the necessity of `output:calibrate_bench` for `form_core` remains untested.
- **Joint Processing Dependencies**: The exact prerequisites for `shape_joint` (beyond `output:activate_joint`) are unresolved, as failure in R12 suggests additional dependencies.
- **Submission Tool Conflicts**: The distinction between `finish_work_order` and `deliver` for product-nova acceptance is unclear, as R07 and R18 show conflicting submission outcomes.
- **Redundant Outputs**: If a tool’s output is both in starting_stock and required for downstream steps (e.g., `output:calibrate_bench`), the order of operations may need reordering.
- **Missing Prerequisites**: The trajectory in R15 failed at `calibrate_bench` despite completing `treat_core`, `activate_joint`, `shape_joint`, and `form_core`, suggesting an unobserved dependency.

## Notes
- **Avoid Reprocessing**: If `inspect` confirms an output is in starting_stock, reprocessing it (e.g., reusing `treat_core`) triggers a `candidate_void` failure.
- **Resource Management**: Each tool consumes 1 work unit; ensure sufficient units for all required steps.
- **Error Handling**: If a step fails due to `missing_processing_prerequisite`, verify all prerequisites are met and reattempt the step.
```