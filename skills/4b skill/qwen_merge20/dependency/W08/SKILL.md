

```markdown
# Skill: Work Order Execution for Targeted Outputs

## Application Procedure
1. **Inspect Available Outputs**: Use the `inspect` tool to verify starting_stock and available_outputs.
2. **Determine Target**: Identify the required output from the work order's acceptance rule.
3. **Execute Required Steps**:
   - For **treated core**: Run `treat_core` directly, then submit via `finish_work_order`.
   - For **form_core**: Run `form_core` if `treat_core` is in starting_stock.
   - For **shape_joint**: Run `shape_joint` after `activate_joint` is available (from starting_stock).
   - For **assemble_unit**: Execute `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`.
   - For **calibrate_bench**: Run `shape_joint` → `assemble_unit` → `calibrate_bench`.
   - For **tune_unit**: Complete `assemble_unit` → `calibrate_bench` → `tune_unit`.
   - For **package_unit**: Run `tune_unit` → `package_unit`.
   - For **product-nova**: Execute full sequence: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`.
   - For **delivery**: Ensure all outputs in the acceptance rule are present, then use `deliver`.
4. **Submit**: Use `finish_work_order` or `deliver` once all required outputs are confirmed via `inspect`.

## Conditional Rules
- **Direct Output**: If the target is `treat_core`, run `treat_core` and submit.
- **Pre-Supplied Inputs**: 
  - `treat_core` and `activate_joint` are in starting_stock.
  - `shape_joint` is in starting_stock for some targets (e.g., calibrate_bench).
- **Dependencies**:
  - `form_core` requires `treat_core` (from starting_stock) and `activate_joint`.
  - `shape_joint` requires `activate_joint` (from starting_stock).
  - `assemble_unit` requires `shape_joint` and `treat_core`.
  - `calibrate_bench` requires `assemble_unit` and `shape_joint`.
  - `tune_unit` requires `calibrate_bench` and `assemble_unit`.
  - `package_unit` requires `tune_unit` and `assemble_unit`.
- **Sequence Enforcement**: 
  - `form_core` must precede `shape_joint`.
  - `shape_joint` must precede `assemble_unit`.
  - `assemble_unit` must precede `calibrate_bench`, `tune_unit`, and `package_unit`.
- **Submission Rules**:
  - `finish_work_order` is used for local/product targets.
  - `deliver` is used for delivery orders when all acceptance rule outputs are present.
  - Repeating a completed operation (e.g., re-running `treat_core` after it's in starting_stock) scraps the workpiece.

## Resolved Cases
- **treat_core**: Directly run `treat_core` and submit.
- **form_core**: Run if `treat_core` is in starting_stock.
- **shape_joint**: Run after `activate_joint` is available.
- **assemble_unit**: Requires full sequence of prior steps.
- **calibrate_bench**: Requires `assemble_unit` and `shape_joint`.
- **tune_unit**: Requires `calibrate_bench` and `assemble_unit`.
- **package_unit**: Requires `tune_unit` and `assemble_unit`.
- **product-nova**: Requires full sequence including `package_unit`.
- **delivery**: Requires all outputs in the acceptance rule.

## Unresolved Cases
1. **Alternative Sequences**: 
   - Could `treat_core` be skipped if `form_core` is in starting_stock?
   - Could `calibrate_bench` be omitted if the core is already treated?
   - Could `tune_unit` be reordered relative to other steps?
2. **Hidden Dependencies**:
   - Does `form_core` require an unlisted input (e.g., `calibrate_bench`)?
   - Does `assemble_unit` require `activate_joint` beyond its stated inputs?
3. **Tool Conflicts**:
   - Could `treat_core` and `form_core` be run in parallel?
   - Could `package_unit` be bypassed if the product meets acceptance criteria without it?
4. **Reprocessing**:
   - Is reprocessing `treat_core` (after it's in starting_stock) allowed?
   - Could `form_core` be rerun if it fails due to missing prerequisites?

## Notes
- **Reprocessing**: Any tool re-run after its output is in starting_stock invalidly scraps the workpiece.
- **Starting Stock**: Pre-available outputs (e.g., `treat_core`, `activate_joint`) do not require tool execution unless explicitly needed by the target.
- **Acceptance Rules**: All outputs in the target’s acceptance rule must be present for submission.
```