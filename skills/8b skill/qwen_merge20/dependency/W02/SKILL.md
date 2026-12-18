

```markdown
# Skill: W02 Work Order Execution Protocol

## Application Procedure
1. **Initial Inspection**: Begin with `inspect` to verify starting_stock and available_outputs.
2. **Dependency Check**: Confirm all prerequisites for the target output using `available_outputs` and `episode_completed_operations`.
3. **Sequential Processing**: Execute required tools in dependency order, reusing completed outputs.
4. **Final Submission**: Use `finish_work_order` for local/product targets or `deliver` for delivery orders after all acceptance criteria are met.
5. **Error Handling**: If a step fails due to missing prerequisites, re-evaluate dependencies and retry.

## Conditional Rules

### 1. Direct Output Production
- **Rule**: If `output:treat_core` is in starting_stock and no prerequisites are missing, apply `treat_core` directly.
- **Evidence**: Confirmed in R01 (2 calls, no hidden dependencies).
- **Exception**: If `output:treat_core` requires further processing (e.g., `form_core`), this rule does not apply.

### 2. Core Formation
- **Rule**: If `output:treat_core` is in starting_stock, execute `form_core` to produce `output:form_core`.
- **Evidence**: Validated in R02 (success without redundant steps).
- **Exception**: If `form_core` fails, check for missing prerequisites like `treat_core` or `assemble_unit` (R11).

### 3. Joint Activation
- **Rule**: If `output:activate_joint` is in starting_stock, apply `shape_joint` directly.
- **Evidence**: Confirmed in R04 (success with `activate_joint` as input).
- **Exception**: If `shape_joint` fails, verify `activate_joint` is available and unprocessed.

### 4. Assembly Prerequisites
- **Rule**: `assemble_unit` requires `output:form_core` and `output:calibrate_bench` (R13, R15).
- **Exception**: If `form_core` is missing, execute it before `assemble_unit` (R02).

### 5. Calibration Dependency
- **Rule**: `calibrate_bench` must be executed before `assemble_unit` or `tune_unit` (R05, R15).
- **Exception**: If `calibrate_bench` is in starting_stock, it can be applied directly.

### 6. Tuning Requirement
- **Rule**: `tune_unit` requires `output:assemble_unit` (R16).
- **Exception**: If `assemble_unit` is missing, execute it before `tune_unit`.

### 7. Packaging Dependency
- **Rule**: `package_unit` requires `output:assemble_unit` and `output:tune_unit` (R17).
- **Exception**: If `package_unit` is omitted, delivery orders will fail (R20).

### 8. Submission Conditions
- **Rule**: Use `finish_work_order` for product targets requiring all outputs in acceptance rules (R01, R05).
- **Rule**: Use `deliver` for delivery orders requiring all outputs in acceptance rules (R08, R20).
- **Exception**: If `package_unit` is required for delivery, it must be executed (R20).

## Unresolved Cases
- **Conflict**: `form_core` may require `treat_core` or `assemble_unit` (R11), but evidence does not specify which is strictly necessary.
- **Dependency Ambiguity**: `assemble_unit` may require additional outputs beyond `form_core` and `calibrate_bench` (R13, R15).
- **Order Flexibility**: Some steps (e.g., `calibrate_bench`, `tune_unit`) may be reordered if independent (R05, R09).
- **Hidden Prerequisites**: Starting_stock may include unobserved dependencies (e.g., `treat_core` needing further processing), but evidence rules these out in some cases (R01).

## Notes
- **Inspection**: Always use `inspect` to validate available_outputs and remaining resources.
- **Work Units**: Each tool consumes 1 work unit; prioritize critical steps to avoid resource exhaustion.
- **Submission**: Ensure all outputs in the target's acceptance rule are completed before submission.
```