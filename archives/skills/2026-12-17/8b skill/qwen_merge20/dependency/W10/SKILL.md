

```markdown
# Skill: Comprehensive Work Order Execution for W10

## Application Procedure
1. **Initial Inspection**: Use `inspect` to verify `available_outputs` and `starting_stock`. Confirm all required outputs for the target (e.g., "treated core", "product-luma", or "delivery") are present or can be generated.
2. **Target-Specific Steps**:
   - **Local Orders**: If the target is a single output (e.g., `output:activate_joint`), apply the corresponding tool directly (e.g., `activate_joint`) and submit via `finish_work_order`.
   - **Product Orders**: Execute the sequence `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit` to ensure all intermediate outputs are available. Submit via `finish_work_order` if the target is "product-luma" or "product-vela".
   - **Delivery Orders**: Ensure `package_unit` is completed before using `deliver` to submit the product. All outputs in the acceptance rule (e.g., `form_core`, `assemble_unit`, `package_unit`) must be present.
3. **Prerequisite Checks**: Verify that tools like `calibrate_bench` are executed before dependent steps (e.g., `tune_unit`, `assemble_unit`). Confirm `shape_joint` requires `activate_joint` from starting_stock.
4. **Submission**: Use `finish_work_order` for local/product orders or `deliver` for delivery orders **only after all required outputs are confirmed** via `inspect`.

## Conditional Rules
- **Direct Core Treatment**: If the target is `output:treat_core` and no other outputs are required, apply `treat_core` directly. This is valid only when starting_stock contains no pre-existing dependencies.
- **Core Formation Requirement**: For product-luma or product-vela, `form_core` must precede `assemble_unit` even if `treat_core` is present in starting_stock. This ensures alignment with product acceptance rules.
- **Joint Shaping Dependency**: `shape_joint` requires `activate_joint` from starting_stock. If missing, prioritize `activate_joint` before `shape_joint`.
- **Calibration Precedence**: `calibrate_bench` must be executed before `tune_unit`, `assemble_unit`, and other downstream steps. Failure to calibrate results in `missing_processing_prerequisite` errors.
- **Packaging as Final Step**: `package_unit` is mandatory for delivery orders. Submit via `deliver` only after `package_unit` is completed.
- **Assembly Dependencies**: `assemble_unit` requires both `form_core` and `shape_joint` outputs. If missing, execute these steps before `assemble_unit`.

## Unresolved Cases
- **Package Unit Prerequisites**: The exact inputs required for `package_unit` are not explicitly defined. The failure in R17 suggests hidden dependencies beyond listed outputs.
- **Calibration Flexibility**: While `calibrate_bench` is required for `tune_unit`, its necessity for other steps (e.g., `assemble_unit`) is untested. Alternative sequences may exist.
- **Treat Core vs. Form Core**: The presence of `treat_core` in starting_stock does not eliminate the need for `form_core` in product-luma workflows. This dependency is context-specific.
- **Order Flexibility**: Steps like `calibrate_bench` and `tune_unit` may be reordered in some workflows, but this instance confirms a strict sequence for success.
- **Tool Failure Scenarios**: The behavior of tools like `assemble_unit` when prerequisites are missing (e.g., no `form_core`) is not fully resolved, though R13 confirms `form_core` is critical.

## Notes
- **Generalization Caution**: This skill applies strictly to the observed conditions in W10. Generalizing to other instances may require additional validation.
- **Resource Management**: Monitor work units and avoid redundant steps (e.g., reusing unprocessed outputs) to prevent permanent workpiece scrapping.
- **Submission Tool Selection**: Use `finish_work_order` for local/product orders and `deliver` for delivery orders. Incorrect tool selection results in rejection.
```