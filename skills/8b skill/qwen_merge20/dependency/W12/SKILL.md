

```markdown
# Skill: W12 Product-orion Assembly and Delivery Workflow

## Application Procedure
1. **Initial Check**: Confirm starting_stock includes `treat_core` and `activate_joint` (pre-supplied). If missing, use `treat_core` tool to generate `output:treat_core` and `activate_joint` tool to generate `output:activate_joint`.
2. **Core Formation**: Execute `form_core` only if `treat_core` is available. This produces `output:form_core`.
3. **Joint Shaping**: Execute `shape_joint` only if `activate_joint` is available. This produces `output:shape_joint`.
4. **Assembly**: Execute `assemble_unit` only if `form_core` and `shape_joint` are available. This produces `output:assemble_unit`.
5. **Calibration**: Execute `calibrate_bench` only if `shape_joint` and `form_core` are available. This produces `output:calibrate_bench`.
6. **Tuning**: Execute `tune_unit` only if `calibrate_bench`, `assemble_unit`, and `form_core` are available. This produces `output:tune_unit`.
7. **Packaging**: Execute `package_unit` only if `assemble_unit` and `tune_unit` are available. This produces `output:package_unit`.
8. **Submission**: Use `finish_work_order` for local/product orders if all required outputs (from steps 2–7) are available. Use `deliver` for delivery orders only if `package_unit` is available and all delivery acceptance rule outputs are fulfilled.

## Conditional Rules
- **Rule 1**: If `treat_core` is missing, use `treat_core` tool directly (confirmed in R01). This is valid for deliverables requiring `output:treat_core` without prerequisites.
- **Rule 2**: `form_core` requires `treat_core` (R11, R13). If `treat_core` is absent, this step fails. Use `treat_core` tool first.
- **Rule 3**: `shape_joint` requires `activate_joint` (R03, R04). If `activate_joint` is missing, use `activate_joint` tool directly.
- **Rule 4**: `assemble_unit` requires `form_core` (R13). If `form_core` is missing, this step fails.
- **Rule 5**: `calibrate_bench` requires `form_core` and `shape_joint` (R14). If either is missing, this step fails.
- **Rule 6**: `tune_unit` requires `assemble_unit`, `form_core`, and `calibrate_bench` (R15). Missing any of these causes failure.
- **Rule 7**: `package_unit` requires `assemble_unit` (R16). If missing, this step fails.
- **Rule 8**: `deliver` requires `package_unit` (R20). If missing, delivery fails with `publication_rejected`.

## Unresolved Cases
- **Conflict**: `form_core` may require `treat_core` (R11) or not (R02), depending on context. Evidence from R02 suggests `form_core` can use pre-existing `treat_core` without reprocessing, but R11 confirms `treat_core` is mandatory in some workflows.
- **Dependency Uncertainty**: `tune_unit` may require `calibrate_bench` (R15) or not (R10). The trajectory in R15 failed due to missing prerequisites, but the exact dependency is untested.
- **Order Sensitivity**: `calibrate_bench` and `tune_unit` may have order dependencies (R10 vs. R15). R10 suggests `calibrate_bench` precedes `tune_unit`, while R15 implies `tune_unit` may fail without `calibrate_bench`.
- **Unlisted Prerequisites**: Some tools (e.g., `shape_joint`) may require hidden inputs like `calibrate_bench` (R12), but this is unconfirmed.
- **Delivery Rule Ambiguity**: `deliver` requires `package_unit` (R20), but the exact acceptance rule for `product-orion` is unspecified (R18). Missing any of the 6 required outputs (including `package_unit`) causes rejection.

## Notes
- **Work Unit Management**: Monitor remaining work units (start with 24). Failed steps (e.g., `form_core` in R11) do not consume work units but invalidate the workpiece.
- **Submission Tool Selection**: Use `finish_work_order` for local/product orders (e.g., `form_core`, `assemble_unit`) and `deliver` for delivery orders (e.g., `package_unit`).
- **Reusability**: Reuse pre-supplied outputs like `treat_core` and `activate_joint` to minimize calls (R02, R03).
- **Error Handling**: If a step fails (e.g., `tune_unit` in R15), discard the workpiece and restart from the last confirmed output.
```