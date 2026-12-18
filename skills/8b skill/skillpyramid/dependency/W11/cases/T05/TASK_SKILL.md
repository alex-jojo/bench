# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-processed core and joint components, following sequential processing steps.

## Possible Strategies
1. Confirm pre-existing core and joint components from starting_stock
2. Execute required processing steps in optimal order
3. Package the completed product
4. Submit for delivery acceptance

## Retrieved Lessons
- **Direct Processing**: Use tools directly when prerequisites are already present in starting_stock (direct-processing-with-prerequisite)
- **Sequential Processing**: Follow dependency order for product delivery (dependency-w11-r08)
- **Workflow Structure**: Adhere to delivery workflow structure with required steps (dependency-w11-r09)

## Execution Checklist
1. **Verify Starting Stock**: Confirm treated_core, formed_core, shaped_joint, and activated_joint are present
2. **Assemble Unit**: Run `assemble_unit` using formed_core and activated_joint
3. **Calibrate Bench**: Run `calibrate_bench` to produce calibrated_fixture
4. **Tune Unit**: Run `tune_unit` using calibrated_fixture
5. **Package Unit**: Run `package_unit` to create final product
6. **Deliver**: Submit product using `deliver` tool

## Cautions
- Ensure all required outputs are available before submission
- Avoid redundant processing of already present components
- Verify work unit availability for each step
- Do not skip calibration steps required for tuning
- Confirm packaging is complete before final delivery