# Product-Luma Assembly Sequence with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified `product-luma` by executing required operations in sequence, validating prerequisites to avoid irreversible workpiece failure.

## Possible Strategies
1. Validate prerequisites for each step using `validate-prerequisites` before executing tools.
2. Execute `shape_joint` (requires `output:activate_joint`, already present in starting stock).
3. Execute `calibrate_bench` (no explicit prerequisites).
4. Execute `assemble_unit` (requires all prior outputs: `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`).
5. Submit via `finish_work_order` once all required outputs are available.

## Retrieved Lessons
- **dependency-w02-r05**: Confirms `product-luma` requires `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` sequence, even with pre-existing `treat_core` and `form_core`.
- **process-with-prerequisite-validation**: Ensures safe execution by validating inputs before each tool call.
- **validate-prerequisites**: Prevents irreversible failure by confirming required inputs are present before executing tools.

## Execution Checklist
1. **Inspect** available outputs to confirm `output:activate_joint` and `output:form_core` are present (from starting stock).
2. **Validate prerequisites** for `shape_joint` using `validate-prerequisites` (confirms `output:activate_joint` is available).
3. **Execute `shape_joint`** to produce `output:shape_joint` (consumes 1 work unit, 1 call).
4. **Execute `calibrate_bench`** to produce `output:calibrate_bench` (no prerequisites; consumes 1 work unit, 1 call).
5. **Validate prerequisites** for `assemble_unit` using `validate-prerequisites` (confirms `form_core`, `activate_joint`, `shape_joint`, and `calibrate_bench` are available).
6. **Execute `assemble_unit`** to produce `output:assemble_unit` (consumes 1 work unit, 1 call).
7. **Inspect** to confirm all required outputs are available (`form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`).
8. **Execute `finish_work_order`** to submit the product (zero cost).

## Cautions
- Do not repeat completed operations (e.g., re-running `form_core` or `activate_joint`) as this permanently scraps the workpiece.
- Ensure `validate-prerequisites` is executed before each tool call to avoid missing prerequisites.
- Respect work unit and call limits: 3 operations (shape_joint, calibrate_bench, assemble_unit) will consume 3 work units and 3 calls.
- If any required output is missing at any step, the workpiece is permanently scrapped.

Current observations and environment feedback always override this skill.