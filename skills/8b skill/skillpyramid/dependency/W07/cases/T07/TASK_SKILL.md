# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential processing chain to deliver a qualified product by leveraging pre-qualified starting stock and required operations.

## Possible Strategies
1. **Verify Starting Stock**: Confirm availability of `form_core`, `treat_core`, and `activate_joint` from starting stock.
2. **Joint Shaping**: Use `shape_joint` on `activate_joint` (already present) to produce `shape_joint`.
3. **Unit Assembly**: Assemble using `form_core` (already present) and `shape_joint` (newly produced).
4. **Calibration**: Run `calibrate_bench` to prepare the fixture.
5. **Tuning**: Execute `tune_unit` to finalize functionality.
6. **Packaging**: Complete `package_unit` to prepare for delivery.
7. **Delivery**: Submit via `deliver` when all required outputs are available.

## Retrieved Lessons
- **Dependency-w07-r02**: Directly use `form_core` from starting stock without reprocessing.
- **Dependency-w07-r04**: Shape joint directly using `activate_joint` (already present).
- **Product-delivery-workflow**: Sequential processing of core, assembly, calibration, tuning, and packaging.

## Execution Checklist
- **Step 1: Shape Joint**  
  - **Action**: `shape_joint`  
  - **Inputs**: `activate_joint` (already present)  
  - **Output**: `shape_joint`  
  - **Check**: Confirm `shape_joint` is available via `inspect`.

- **Step 2: Assemble Unit**  
  - **Action**: `assemble_unit`  
  - **Inputs**: `form_core` (already present), `shape_joint` (from Step 1)  
  - **Output**: `assemble_unit`  
  - **Check**: Validate `assemble_unit` via `inspect`.

- **Step 3: Calibrate Bench**  
  - **Action**: `calibrate_bench`  
  - **Inputs**: None (fixture calibration is standalone)  
  - **Output**: `calibrate_bench`  
  - **Check**: Confirm calibration success via `inspect`.

- **Step 4: Tune Unit**  
  - **Action**: `tune_unit`  
  - **Inputs**: `assemble_unit` (from Step 2)  
  - **Output**: `tune_unit`  
  - **Check**: Ensure tuning completes without errors.

- **Step 5: Package Unit**  
  - **Action**: `package_unit`  
  - **Inputs**: `tune_unit` (from Step 4)  
  - **Output**: `package_unit`  
  - **Check**: Verify packaging success via `inspect`.

- **Step 6: Deliver**  
  - **Action**: `deliver`  
  - **Inputs**: All outputs from Steps 1–5  
  - **Check**: Confirm `deliver` acceptance rule is satisfied via `inspect`.

## Cautions
- **Resource Limits**: Ensure 24 work units are sufficient for all steps.
- **Prerequisite Checks**: Skip redundant steps (e.g., `form_core`) if outputs are already present.
- **Sequential Execution**: Missing any step (e.g., skipping `calibrate_bench`) invalidates delivery.
- **Inspection**: Always validate outputs via `inspect` before proceeding.
Current observations and environment feedback always override this skill.