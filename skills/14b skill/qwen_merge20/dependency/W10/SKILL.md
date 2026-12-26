

# Synthesized Skill: Optimal Processing Workflow for Product Assembly and Delivery

## Application Procedure

1. **Inspect Initial State**: Use `inspect` to verify starting_stock contents and available_outputs. Identify which tools' outputs are already present (e.g., `output:treat_core`, `output:activate_joint`).

2. **Determine Target Requirements**: Confirm the target (e.g., `product-luma`, `product-vela`, `output:package_unit`) and its acceptance rules. For delivery, ensure all required outputs (e.g., `assemble_unit`, `calibrate_bench`, `package_unit`) are explicitly needed.

3. **Execute Required Processing**:
   - **Core-Forming**: If `output:form_core` is needed and not in starting_stock:
     - If `calibrate_bench` is required (as per R11), execute it first.
     - Then run `form_core`.
   - **Joint Processing**: For `output:shape_joint`, ensure `output:activate_joint` is available (R12). If not, execute `activate_joint` first.
   - **Assembly**: To produce `output:assemble_unit`, ensure `output:shape_joint` and `output:activate_joint` are available (R13). If `calibrate_bench` is required (R15), execute it after `assemble_unit`.
   - **Calibration**: If `calibrate_bench` is needed (e.g., for `tune_unit` or delivery), execute it after all dependent steps (e.g., `assemble_unit`).
   - **Tuning and Packaging**: For `output:tune_unit`, ensure `calibrate_bench` is completed (R16). For `package_unit`, confirm `tune_unit` is available (R17).

4. **Submit Final Output**:
   - For standalone outputs (e.g., `output:treat_core`, `output:form_core`), use `finish_work_order` once the target is available.
   - For product delivery, use `deliver` only after all required outputs (e.g., `assemble_unit`, `calibrate_bench`, `package_unit`) are present (R08, R20).

5. **Avoid Redundancy**: Never re-run completed operations (e.g., `form_core` if already in starting_stock). Repeating steps scraps the workpiece (R02).

---

## Conditional Rules

| Tool | Prerequisites | Notes |
|------|---------------|-------|
| `form_core` | If `calibrate_bench` is required (R11), execute it first. | Ruled out in R02 if `calibrate_bench` is not needed. |
| `shape_joint` | `output:activate_joint` must be available (R12). | Untested: Could `treat_core` be a prerequisite? |
| `assemble_unit` | Requires `output:shape_joint`, `output:activate_joint`, and possibly `calibrate_bench` (R15). | Ruled out in R06 if starting_stock includes pre-processed outputs. |
| `calibrate_bench` | Must follow `assemble_unit` (R15). | Untested: Could it precede `form_core`? |
| `tune_unit` | Requires `calibrate_bench` (R16). | Untested: Could `package_unit` be a prerequisite? |
| `package_unit` | Requires `tune_unit` (R17). | Ruled out in R19 if `package_unit` is missing. |
| `deliver` | All delivery acceptance rule outputs (e.g., `package_unit`, `calibrate_bench`) must be present (R20). | Ruled out if `package_unit` is unexecuted. |

---

## Unresolved Cases

1. **Calibration Dependency**: Is `calibrate_bench` universally required for `form_core` (R11) or only in specific configurations? Evidence is conflicting (R02 vs. R11).

2. **Order Flexibility**: Can independent operations (e.g., `inspect`, `tune_unit`) be reordered without affecting outcomes? R05 suggests `inspect` is optional, but R19 implies order may matter for acceptance.

3. **Pre-Existing Outputs**: Do pre-loaded outputs (e.g., `output:activate_joint`, `output:treat_core`) bypass prerequisites for other tools (e.g., `form_core`)? R02 and R11 show conflicting outcomes.

4. **Acceptance Rules**: Are product-specific rules (e.g., `product-luma`, `product-vela`) fully defined? R18 and R19 indicate incomplete understanding of required outputs.

---

## Key Constraints

- **Single-Use Processing**: Repeating a completed operation (e.g., `form_core`) permanently scraps the workpiece (R02).
- **Work Units**: Ensure sufficient work units remain for all required steps (e.g., 20 units in R09).
- **Submission Timing**: Submit via `finish_work_order` or `deliver` only when all target outputs are available (R08, R20).

This skill balances observed dependencies with unresolved uncertainties, ensuring minimal calls and adherence to tool-specific prerequisites.