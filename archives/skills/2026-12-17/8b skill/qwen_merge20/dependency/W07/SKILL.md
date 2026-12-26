

```markdown
# Skill: W07 Work Order Execution Protocol

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify available_outputs and starting_stock.
2. **Determine Target Type**:
   - **Local Order**: Use `finish_work_order` for single-output targets.
   - **Product/Delivery Order**: Ensure all acceptance rule outputs are completed.
3. **Execute Required Steps in Order**:
   - **Core Preparation**: 
     - If `treat_core` is in starting_stock, execute `form_core` directly.
     - If `form_core` is needed, execute `treat_core` first.
   - **Joint Processing**:
     - If `activate_joint` is in starting_stock, execute `shape_joint` directly.
     - If `shape_joint` is required, execute `activate_joint` first.
   - **Assembly**:
     - Execute `assemble_unit` only after `shape_joint` and `form_core` are complete.
   - **Calibration**:
     - Execute `calibrate_bench` before `tune_unit` or `package_unit`.
   - **Final Steps**:
     - For delivery: Execute `package_unit` after `tune_unit` and `calibrate_bench`.
     - For local orders: Use `finish_work_order` after completing the target output.

## Conditional Rules
- **Direct Invocation**:
  - If `output:treat_core` is in starting_stock, invoke `form_core` directly (R01).
  - If `output:activate_joint` is in starting_stock, invoke `shape_joint` directly (R03).
  - If `output:assemble_unit` is the target and `shape_joint`/`form_core` are available, invoke `assemble_unit` directly (R05).
- **Sequential Dependencies**:
  - `form_core` requires `treat_core` (R02, R13).
  - `assemble_unit` requires `shape_joint` and `form_core` (R14, R13).
  - `tune_unit` requires `assemble_unit` (R16).
  - `package_unit` requires `calibrate_bench` and `tune_unit` (R17, R18).
  - `deliver` requires all outputs in the acceptance rule (R08, R20).
- **Submission**:
  - Use `finish_work_order` for local orders (R02, R05).
  - Use `deliver` for product/delivery orders (R08, R20).
  - Always inspect before submission to confirm all prerequisites.

## Unresolved Cases
1. **Form_core Dependencies**:
   - Whether `calibrate_bench` is required for `form_core` (R11).
   - If `treat_core` is absent, does `form_core` require `assemble_unit` (R13)?
2. **Shape_joint Prerequisites**:
   - Could `calibrate_bench` or `tune_unit` be required for `shape_joint` (R12)?
3. **Package_unit Requirements**:
   - Is `calibrate_bench` or `tune_unit` a hidden prerequisite for `package_unit` (R17, R18)?
4. **Assembly Flexibility**:
   - Can `assemble_unit` succeed without `form_core` if `treat_core` is present (R13)?
5. **Delivery Variations**:
   - Does `product-nova` require `package_unit` or `tune_unit` (R19)?
6. **Resource Constraints**:
   - If work units are insufficient, direct invocations may fail (R01, R02).

## Notes
- **Inspection is mandatory** before each tool invocation to avoid missing prerequisites.
- **No redundant steps** are allowed; repeating a completed operation scraps the workpiece (R01, R13).
- **Dependencies are context-specific**; this skill applies to the observed W07 instance only.
- **Submission validation** ensures outputs match the target's acceptance rule (R08, R20).
```