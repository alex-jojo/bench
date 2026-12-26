

```markdown
# Skill: W05 Work Order Execution Protocol

## Application Procedure
1. **Identify Target Output**: Determine if the work order requires a local target (e.g., `output:treat_core`) or a product/delivery target (e.g., `output:assemble_unit` or `deliver`).
2. **Check Starting Stock**: Verify available outputs from `starting_stock` (e.g., `output:activate_joint`, `output:treat_core`).
3. **Execute Required Processing**:
   - For **direct production** (e.g., `treat_core`, `activate_joint`, `shape_joint`): Use the tool directly if prerequisites are met.
   - For **sequential dependencies** (e.g., `assemble_unit`, `tune_unit`): Ensure all prerequisites (e.g., `form_core`, `calibrate_bench`, `assemble_unit`) are completed.
   - For **conditional steps** (e.g., `form_core` if `treat_core` is present): Proceed based on available outputs.
4. **Inspect Progress**: Use `inspect` after each step to confirm outputs and track completed operations.
5. **Submit Final Output**: Use `finish_work_order` for local/product targets or `deliver` for delivery orders once all acceptance rules are satisfied.

## Conditional Rules
### 1. **Direct Production of Core/Treatment Outputs**
- **`treat_core`**: Execute directly if `output:treat_core` is the target (no prerequisites required). Confirm via `inspect` before submission using `finish_work_order`.
- **`form_core`**: Execute directly if `output:treat_core` is present in starting_stock. Otherwise, require `treat_core` first.
- **`activate_joint`**: Execute directly if `output:activate_joint` is the target (no prerequisites required). Confirm via `inspect` before submission using `finish_work_order`.
- **`shape_joint`**: Execute directly if `output:activate_joint` is in starting_stock. Confirm via `inspect` before submission using `finish_work_order`.

### 2. **Sequential Processing for Assembly/Tuning**
- **`assemble_unit`**: Requires `output:shape_joint`, `output:activate_joint`, and `output:calibrate_bench`. If `output:treat_core` is present, it is not a prerequisite.
- **`tune_unit`**: Requires `output:assemble_unit` and `output:calibrate_bench`. If `output:form_core` is present, it is not a prerequisite.
- **`package_unit`**: Requires `output:tune_unit` (confirmed in R18). If omitted, submission via `deliver` will fail.

### 3. **Calibration and Tuning Dependencies**
- **`calibrate_bench`**: Required for `tune_unit` (confirmed in R17). If omitted, `tune_unit` will fail.
- **`tune_unit`**: Must follow `assemble_unit` (confirmed in R16). If `assemble_unit` is missing, `tune_unit` will fail.

### 4. **Submission Rules**
- **Local/Product Targets**: Use `finish_work_order` after producing the required output (e.g., `output:form_core`, `output:assemble_unit`).
- **Delivery Orders**: Use `deliver` only after all outputs in the acceptance rule are completed (e.g., `package_unit` for delivery). If `package_unit` is missing, submission will fail.

## Unresolved Cases
### 1. **Alternative Paths for Core Formation**
- If `output:treat_core` is absent, `form_core` may require additional steps (e.g., `calibrate_bench` or `shape_joint`). This is untested but possible.
- If `output:form_core` is required and `treat_core` is absent, the trajectory may fail unless alternative inputs are available.

### 2. **Dependency Conflicts**
- The `assemble_unit` tool may require unobserved prerequisites (e.g., `package_unit` or `inspect`). This is untested but could affect success.
- The `tune_unit` tool may require additional outputs (e.g., `package_unit` or `calibrate_bench`) beyond the listed prerequisites. This is untested.

### 3. **Resource Constraints**
- Work unit exhaustion could affect processing success. The example uses 2 work units for `treat_core` and submission, but efficiency varies with starting resources.

### 4. **Order of Operations**
- Some steps (e.g., `calibrate_bench` vs. `shape_joint`) may be reordered without violating dependencies. This is untested but possible.

## Evidence-Ruled Out
- **Redundant Steps**: Tools like `calibrate_bench` or `assemble_unit` are unnecessary for direct targets like `treat_core` or `activate_joint`.
- **Incorrect Submission**: Using `deliver` instead of `finish_work_order` for local targets or omitting `package_unit` for delivery will fail.
- **Repeating Operations**: Reusing completed tools (e.g., `treat_core`) scraps the workpiece and ends the order.

## Preserved Alternatives
- If the target requires additional outputs (e.g., packaging), the skill does not apply.
- Other tools (e.g., `shape_joint` for joints, `form_core` for cores) may be relevant in different contexts.
```