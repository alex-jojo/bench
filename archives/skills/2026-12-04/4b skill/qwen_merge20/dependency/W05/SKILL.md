

```markdown
# Skill: Work Order Execution for Target Outputs

## Application Procedure
1. **Identify Target Output**: Determine the required output from the work order.
2. **Check Starting Stock**: Confirm availability of required starting outputs (e.g., `output:activate_joint`, `output:treat_core`).
3. **Process in Order**: Execute required tools sequentially, ensuring all prerequisites are met.
4. **Submit via `finish_work_order` or `deliver`**: Use the appropriate submission tool when the target output is achieved.
5. **Inspect and Validate**: Use `inspect` to confirm available outputs and operations before proceeding.

## Conditional Rules

### 1. Direct Processing for `output:treat_core`
- **If target is `output:treat_core`**:
  - Execute `treat_core` directly.
  - No prior steps (e.g., `form_core`, `shape_joint`) are required.
  - **Success**: Submit via `finish_work_order` or `deliver`.

### 2. `form_core` Requires `treat_core`
- **If target is `output:form_core`**:
  - **Prerequisite**: `treat_core` must be available (from starting stock or prior steps).
  - Execute `form_core`.
  - **Success**: Submit via `finish_work_order` or `deliver`.

### 3. `activate_joint` for Target `output:activate_joint`
- **If target is `output:activate_joint`**:
  - Execute `activate_joint` directly.
  - **Success**: Submit via `finish_work_order` or `deliver`.

### 4. `shape_joint` Requires `activate_joint`
- **If target is `output:shape_joint`**:
  - **Prerequisite**: `activate_joint` must be available (from starting stock or prior steps).
  - Execute `shape_joint`.
  - **Success**: Submit via `finish_work_order` or `deliver`.

### 5. `assemble_unit` Requires Multiple Inputs
- **If target is `output:assemble_unit`**:
  - **Prerequisites**: `treat_core`, `form_core`, `shape_joint`, and `activate_joint` must be available.
  - Execute `assemble_unit`.
  - **Success**: Submit via `finish_work_order` or `deliver`.

### 6. `tune_unit` Requires `assemble_unit` and `calibrate_bench`
- **If target is `output:tune_unit`**:
  - **Prerequisites**: `assemble_unit` and `calibrate_bench` must be available.
  - Execute `tune_unit`.
  - **Success**: Submit via `finish_work_order` or `deliver`.

### 7. `package_unit` Required for Delivery
- **If target is `output:package_unit`**:
  - **Prerequisite**: All outputs in the product-vela acceptance rule must be completed (e.g., `assemble_unit`, `tune_unit`).
  - Execute `package_unit`.
  - **Success**: Submit via `deliver`.

### 8. `calibrate_bench` Requires `treat_core`
- **If `calibrate_bench` is needed**:
  - **Prerequisite**: `treat_core` must be available.
  - Execute `calibrate_bench`.
  - **Note**: Failure may indicate untested dependencies (e.g., missing intermediate steps).

### 9. Sequence-Dependent Processing
- **If steps are sequential** (e.g., `treat_core` → `form_core` → `shape_joint` → `assemble_unit`):
  - Follow the exact order to ensure compatibility with downstream tools.
  - **Failure**: Missing prerequisites (e.g., `form_core` for `assemble_unit`) result in rejection.

## Unresolved Cases
- **Unobserved Dependencies**: Some steps (e.g., `shape_joint`, `assemble_unit`, `tune_unit`) fail despite available prerequisites, suggesting untested dependencies (e.g., tool-specific requirements, intermediate states).
- **Order Flexibility**: The necessity of `calibrate_bench` before `assemble_unit` is unconfirmed. Alternative sequences may be valid but untested.
- **Resource Constraints**: Missing outputs (e.g., `package_unit`) in delivery scenarios indicate that all acceptance rule outputs must be explicitly generated, even if not directly tied to the target.

## Key Constraints
- **No Repeats**: Repeating completed operations scraps the workpiece.
- **No Skipping Prerequisites**: Missing inputs (e.g., `form_core` for `assemble_unit`) result in failure.
- **Submission Rules**: Use `finish_work_order` for local/product targets; use `deliver` for delivery orders if acceptance criteria are met.

## Notes
- **Starting Stock**: Preloaded outputs (e.g., `activate_joint`, `treat_core`) reduce required steps.
- **Inspection**: Always verify available outputs and prerequisites before executing tools.
- **Work Units**: Inspections and submissions cost zero work units; processing attempts consume units.
```