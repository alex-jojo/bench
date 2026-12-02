

```markdown
# Synthesized Skill for Work Order Completion in Instance W12

## Application Procedure
1. **Identify Target Output**: Determine the required deliverable (e.g., `output:treat_core`, `product-orion`, `deliver`, etc.) from the work order.
2. **Check Starting Stock**: Verify which outputs are preloaded in `starting_stock` (e.g., `output:activate_joint`, `output:treat_core`).
3. **Execute Required Processing**:
   - For **`output:treat_core`**: Directly call `treat_core` if no prerequisites are required.
   - For **`output:form_core`**: Execute `form_core` if not in starting_stock.
   - For **`output:assemble_unit`**: Ensure `form_core` is completed first.
   - For **`output:shape_joint`**: Confirm `output:activate_joint` is available (either from starting_stock or via `activate_joint`).
   - For **`output:calibrate_bench`**: Complete `shape_joint` and `activate_joint` before calibration.
   - For **`product-orion`**: Follow the sequence `form_core → treat_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit`.
   - For **`deliver`**: Ensure all required outputs for the product (e.g., `package_unit`, `tune_unit`) are generated.
4. **Validate Outputs**: Use `inspect` to confirm all required outputs are present in `available_outputs`.
5. **Submit**: Use `finish_work_order` for local targets or `deliver` for product delivery, ensuring all acceptance rules are satisfied.

## Conditional Rules
- **Prerequisite Dependencies**:
  - `form_core` → `assemble_unit` (required for assembly).
  - `activate_joint` → `shape_joint` (activation is a prerequisite for shaping).
  - `assemble_unit` + `form_core` → `package_unit` (both must be completed before packaging).
  - `calibrate_bench` requires `shape_joint` (untested but inferred from failures).
  - `tune_unit` requires `assemble_unit` and `shape_joint` (unconfirmed dependency).
  - `deliver` requires `package_unit` and all intermediate outputs (e.g., `tune_unit`, `calibrate_bench`).

- **Submission Constraints**:
  - `finish_work_order` only succeeds when the target output is present (e.g., `output:treat_core`).
  - `deliver` only succeeds when all product acceptance rules are met (e.g., `package_unit`, `tune_unit`, `assemble_unit`).

- **Resource Management**:
  - Reusing `output:activate_joint` or `output:treat_core` from starting_stock is allowed.
  - Repeating completed operations (e.g., re-running `form_core`) scrapps the workpiece and ends the order.

## Unresolved Cases
1. **Ambiguous Dependencies**:
   - Whether `calibrate_bench` requires `shape_joint` or `tune_unit` (untested in this instance).
   - If `treat_core` can bypass `form_core` for certain targets (e.g., `product-orion`).
   - Whether `assemble_unit` can be replaced by `package_unit` in some contexts (unconfirmed).

2. **Sequence Flexibility**:
   - Can `calibrate_bench` be executed before `shape_joint` or `tune_unit` (no evidence confirms this).
   - Are `tune_unit` and `package_unit` strictly required for `product-orion` or delivery (some trajectories suggest they are, but others are inconclusive).

3. **Alternative Paths**:
   - Could `output:form_core` be generated without `treat_core` (e.g., via a different tool)? Not ruled out by this data.
   - Is `inspect` required to validate intermediate outputs before submission (not explicitly tested).

## Preserved Constraints
- **Irreversibility**: All processing steps are single-use; repeating a completed operation scrapps the workpiece.
- **Output Requirements**: Each deliverable has fixed acceptance rules (e.g., `product-orion` requires all listed outputs).
- **Submission Validity**: `deliver` only succeeds when all required outputs are present, confirmed by terminal inspection.
```