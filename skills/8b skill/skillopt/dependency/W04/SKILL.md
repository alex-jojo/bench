

## Dependencies
- **form_core**: Requires `shape_joint` and `calibrate_bench` (outputs) as inputs. Acceptance: both must be available.
- **activate_joint**: Requires `shape_joint` and `calibrate_bench` (outputs) as inputs. Acceptance: both must be available.
- **assemble_unit**: Requires `form_core`, `activate_joint`, and `shape_joint` (outputs) as inputs. Acceptance: all must be available.
- **shape_joint**: Requires `form_core` and `tune_unit` (outputs) as inputs. Acceptance: both must be available.
- **package_unit**: Requires `assemble_unit` and `tune_unit` (outputs) as inputs. Acceptance: both must be available.
- **deliver**: Requires `package_unit` and `assemble_unit` (outputs) as inputs. Acceptance: both must be available.
- **tune_unit**: Requires `assemble_unit`, `form_core`, `activate_joint`, and `shape_joint` (outputs) as inputs (Group 1) and `calibrate_bench` (Group 2) as inputs. Acceptance: all must be available.
- **calibrate_bench**: No prerequisites (Group 2).
- **treat_core**: Required as input for `form_core` (Group 2).

## Submission Requirements
To use `finish_work_order`, all outputs in the target's acceptance rule must be completed. For example, `product-solis` requires `assemble_unit` and `package_unit` to be present in `available_outputs` before submission. If target is `delivered`, `deliver` requires `package_unit` and `assemble_unit`.

## Processing Dependencies
- `tune_unit` must complete before `shape_joint` can execute.
- `calibrate_bench` must complete before `assemble_unit` can execute.
- `assemble_unit` must complete before `package_unit` and `tune_unit` can execute.
- `form_core` and `activate_joint` require `shape_joint` and `calibrate_bench` to be completed before execution.
- `tune_unit` also requires `calibrate_bench` (Group 2) as a prerequisite.

## Ordered Decisions
- If target == 'delivered': `treat_core` → `form_core` → `activate_joint` (requires `calibrate_bench`) → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`
- If target == 'product-solis': `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `finish_work_order`
- If target is specific output (e.g., `output:activate_joint`): `treat_core` → `form_core` → `activate_joint` → `finish_work_order`
