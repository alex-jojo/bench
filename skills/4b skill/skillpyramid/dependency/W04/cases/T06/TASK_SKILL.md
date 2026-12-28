# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to produce and deliver a qualified product using pre-supplied starting stock and tool dependencies.

## Possible Strategies
1. **Core Preparation**: Run `form_core` to generate the formed core from the pre-supplied treated core.
2. **Joint Preparation**: Process joints via `activate_joint` and `shape_joint` using the pre-supplied treated core.
3. **Assembly**: Combine core and joint components using `assemble_unit`.
4. **Packaging**: Finalize product packaging using `package_unit`.
5. **Delivery**: Submit the completed product via `deliver` after verifying all required outputs.

## Retrieved Lessons
- **Core Preparation**: `form_core` is required when `treated_core` is present (as confirmed by the starting stock).
- **Joint Preparation**: `activate_joint` and `shape_joint` are sequential steps for joint processing.
- **Assembly**: `assemble_unit` combines core and joint outputs.
- **Packaging**: `package_unit` is mandatory for final delivery.
- **Delivery**: `deliver` is used only when all required outputs are present.

## Execution Checklist
1. **Verify Starting Stock**:
   - Confirm `treated_core` and `tuned_unit` (tuning-station output) are present.
   - Confirm `calibrated_fixture` (calibrate_bench output) is pre-supplied.

2. **Run Core Preparation**:
   - Execute `form_core` to produce `form_core` output (requires `treated_core`).

3. **Run Joint Preparation**:
   - Execute `activate_joint` (requires `treated_core`).
   - Execute `shape_joint` (requires `activated_joint`).

4. **Run Assembly**:
   - Execute `assemble_unit` (requires `form_core` and `shape_joint`).

5. **Run Packaging**:
   - Execute `package_unit` (requires `assembled_unit`).

6. **Verify Outputs**:
   - Ensure `package_unit` is present and all required outputs are generated.

7. **Submit for Delivery**:
   - Execute `deliver` to submit the product for acceptance.

## Cautions
- **Irreversible Processing**: Once a tool is used, its output cannot be reused. Ensure all prerequisites are met before processing.
- **Work Unit Management**: Each processing step costs 1 work unit. Track remaining work units to avoid exceeding limits.
- **Pre-Supplied Outputs**: Do not reprocess `treated_core`, `tuned_unit`, or `calibrated_fixture` as they are already present.
- **Order Dependency**: Steps must follow the sequence outlined to avoid missing prerequisites or invalid workflows.
- **Submission Check**: Only use `deliver` when all required outputs (e.g., `package_unit`) are present in the final product.

Current observations and environment feedback always override this skill.