

```markdown
# Skill: Comprehensive Work Order Execution for Product Assembly

## Application Procedure
1. **Initial Inspection**: Begin with `inspect` to verify starting_stock and available_outputs.
2. **Target Analysis**: Determine the deliverable type (local/product) and its acceptance rule.
3. **Sequential Processing**: Execute required tools in order, ensuring prerequisites are met.
4. **Final Submission**: Use `finish_work_order` for local targets or `deliver` for product orders after all required outputs are available.

## Conditional Rules

### 1. Direct Output Production
- **If** the target is `output:treat_core` and starting_stock has no prior operations:
  - Apply `treat_core` directly (R01).
- **If** the target is `output:activate_joint` and no prior operations:
  - Use `activate_joint` directly (R03).
- **If** the target is `output:shape_joint` and `output:activate_joint` is available:
  - Apply `shape_joint` directly (R04).

### 2. Core Formation Dependency
- **If** the target requires `output:form_core` and `output:treat_core` is present in starting_stock:
  - Execute `form_core` (R02).
- **If** `form_core` fails due to missing prerequisites:
  - Ensure `treat_core` is processed first (R11).

### 3. Assembly Requirements
- **If** the target requires `output:assemble_unit`:
  - **Must** have `output:form_core` and `output:treat_core` (R05).
  - **If** `form_core` is missing, execute it before `assemble_unit` (R13).

### 4. Joint Shaping Dependency
- **If** the target requires `output:shape_joint`:
  - **Must** have `output:activate_joint` (R12).
  - If `activate_joint` is missing, execute it first (R03).

### 5. Calibration and Tuning
- **If** the target requires `output:calibrate_bench`:
  - **Must** have `output:shape_joint` (R14).
- **If** the target requires `output:tune_unit`:
  - **Must** have `output:calibrate_bench` (R16).
  - **If** `tune_unit` fails, verify `calibrate_bench` was completed (R15).

### 6. Packaging Dependency
- **If** the target is a product delivery:
  - **Must** have `output:package_unit` (R20).
  - Execute `package_unit` after `tune_unit` (R17).

### 7. Submission Rules
- **Use `finish_work_order`** for local targets requiring:
  - `assemble_unit` and `treat_core` (R05).
  - `shape_joint` and `calibrate_bench` (R06).
- **Use `deliver`** for product orders requiring all outputs in the acceptance rule (R08).

## Unresolved Cases
- **Tool Dependencies**: Some tools (e.g., `calibrate_bench`, `tune_unit`) may have untested prerequisites (R14, R16).
- **Order Flexibility**: Reordering steps (e.g., `calibrate_bench` before `assemble_unit`) may be valid but unconfirmed (R09).
- **Unused Starting Stock**: Outputs like `shape_joint` or `activate_joint` may be irrelevant in certain workflows (R10).
- **Missing Prerequisites**: `package_unit` failure could stem from unobserved dependencies (R17).

## Evidence-Based Exclusions
- **Single-Use Constraint**: Repeating a tool (e.g., `activate_joint`) after success scraps the workpiece (R03).
- **Inspection Necessity**: Skipping post-processing inspections risks undetected failures (R03).
- **Submission Specificity**: `deliver` is required for product orders, while `finish_work_order` is for local targets (R08).

## Notes
- This skill applies to the observed case of W09. Alternative workflows may exist for different targets or starting stocks.
- All rules are derived from evidence in the provided trajectories and cannot be generalized without further testing.
```