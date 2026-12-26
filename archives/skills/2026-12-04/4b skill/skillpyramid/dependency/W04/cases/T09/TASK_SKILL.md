# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a structured sequence of processing steps to produce and deliver a qualified product, ensuring all required outputs are met through dependency validation.

## Possible Strategies
Follow the defined toolchain order: core-forming → joint-shaping → assembly → core-treatment → joint-activation → tuning → packaging → delivery. Validate intermediate outputs via `inspect` after each step.

## Retrieved Lessons
- **sequential-toolchain-execution-for-product-completion**: Execute steps in defined order, reusing starting stock where possible.
- **dependency-w04-r06**: Calibrate bench directly produces required output when no prerequisites exist.
- **dependency-w04-r04**: Required outputs include formed core, treated core, activated joint, and shaped joint.
- **dependency-w04-r08**: Pre-existing outputs (e.g., calibrated fixture) reduce redundant processing.
- **dependency-w04-r10**: Minimal steps are executed to avoid resource waste.

## Execution Checklist
1. **form_core** (Run core-forming station to produce formed core output)
2. **shape_joint** (Run joint-shaping station to produce shaped joint output)
3. **assemble_unit** (Run assembly station to produce assembly-station output)
4. **treat_core** (Run core-treatment station to produce treated core output)
5. **activate_joint** (Run joint-activation station to produce activated joint output)
6. **tune_unit** (Run tuning station to produce tuning-station output)
7. **package_unit** (Run packaging station to produce packaging-station output)
8. **deliver** (Submit product for delivery acceptance)

**State Checks**:
- Confirm `inspect` reports availability of all required outputs after each step.
- Ensure no missing prerequisites (e.g., `treat_core` must precede `activate_joint`).
- Validate `available_outputs` contains all required outputs before delivery.

## Cautions
- Processing steps are single-use; incorrect order or missing steps will scrap the workpiece.
- Missing `package_unit` output will fail delivery (as seen in dependency-w04-r20).
- Reuse starting stock outputs (e.g., calibrated fixture) to avoid redundant processing.
- If `inspect` confirms outputs are available, proceed to next step; otherwise, re-order or re-attempt.