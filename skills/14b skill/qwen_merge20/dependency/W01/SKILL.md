

# Synthesized Skill: Target-Specific Processing Workflow for W01

## Application Procedure
1. **Identify Target Output**: Determine the requested deliverable (e.g., `product-nova`, `product-luma`, `output:calibrate_bench`, etc.) and verify its acceptance rules via inspection.
2. **Check Starting Stock**: Use `inspect` to confirm pre-existing outputs (e.g., `output:activate_joint`, `output:treat_core`) and remaining work units.
3. **Execute Required Steps**:
   - **For `output:treat_core`**: Directly run `treat_core` if not present in starting stock.
   - **For `output:form_core`**: Execute `form_core` only if not pre-existing (e.g., if `output:form_core` is required but missing).
   - **For `product-nova`**: Follow the sequence: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `package_unit` → `finish_work_order`.
   - **For `product-luma`**: Complete `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and ensure `assemble_unit` is included (R18).
   - **For `output:package_unit`**: Ensure `tune_unit` is completed before packaging (R17).
4. **Reuse Outputs**: Leverage existing outputs (e.g., `output:activate_joint` from starting stock) to avoid redundant processing.
5. **Submit**: Use `finish_work_order` for product targets or `deliver` for delivery orders only after all required outputs are confirmed via inspection.

---

## Conditional Rules

### Prerequisite Dependencies
- **`form_core`**: Requires unmet prerequisites if executed after `calibrate_bench` or `shape_joint` (R11).
- **`assemble_unit`**: Requires `form_core` (R13) and possibly `calibrate_bench` (R14).
- **`tune_unit`**: Requires `assemble_unit` and `package_unit` (R15, R17).
- **`package_unit`**: Requires `tune_unit` (R17).

### Output-Specific Workflows
- **`output:calibrate_bench`**: Directly execute `calibrate_bench` if no prior processing is required (R06).
- **`output:shape_joint`**: Requires `output:activate_joint` (R04).
- **`product-nova`**: Must include `package_unit` (R19); skipping it causes submission failure (R19).
- **`product-luma`**: Requires all of `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and `assemble_unit` (R18).

### Resource Constraints
- Processing is single-use; repeating steps scrapps the workpiece.
- Use `inspect` to confirm `available_outputs` and `episode_completed_operations` before proceeding.

---

## Unresolved Cases
1. **Ordering Flexibility**: 
   - Can `calibrate_bench` precede `form_core` for `product-nova` (R07 vs. R19)? 
   - Can `tune_unit` replace `package_unit` in delivery workflows (R20)?
2. **Hidden Dependencies**: 
   - Does `assemble_unit` require `treat_core` (R13)? 
   - Is `tune_unit` dependent on `inspect` (R16)?
3. **Alternative Paths**: 
   - Could `output:form_core` be derived from `treat_core` + other steps (R02)? 
   - Is `shape_joint` dependent on `assemble_unit` (R12)?

---

## Evidence-Ruled-Out Cases
- **`treat_core`** alone is insufficient for `product-luma` (R18).
- **`assemble_unit`** cannot be executed without `form_core` (R13).
- **`deliver`** fails without `output:package_unit` (R20).
- Repeating steps (e.g., re-running `form_core`) permanently scrapps the workpiece (R05, R11).

---

## Notes
- Always prioritize the "fewest calls" rule by reusing outputs and avoiding redundant steps.
- Use `inspect` to infer missing prerequisites (e.g., `tune_unit` requires `package_unit`).
- Submission tools (`finish_work_order`, `deliver`) must be used only after all required outputs are confirmed.