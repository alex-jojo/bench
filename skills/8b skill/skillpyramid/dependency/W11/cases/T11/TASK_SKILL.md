# Product Delivery with Core Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a product delivery task using pre-existing treated and formed cores, generating all required outputs in the correct sequence before submission.

## Possible Strategies
1. Use pre-existing cores to minimize redundant processing
2. Follow sequential processing to meet acceptance rule requirements
3. Ensure all outputs are generated before delivery

## Retrieved Lessons
- **direct-processing-with-prerequisite**: Execute tools directly when prerequisites are present in starting_stock
- **dependency-w11-r19**: Delivery requires all outputs in the acceptance rule (including packaging)
- **dependency-w11-r09**: Valid workflow includes shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver

## Execution Checklist
1. **Confirm Core Availability**: Verify treated_core and formed_core are present in starting_stock
2. **Activate Joint**: Run `activate_joint` to produce activated_joint (required for shaping)
3. **Shape Joint**: Execute `shape_joint` to generate shaped_joint (prerequisite for assembly)
4. **Assemble Unit**: Run `assemble_unit` using shaped_joint and formed_core
5. **Calibrate Bench**: Execute `calibrate_bench` to produce calibrated_fixture (required for tuning)
6. **Tune Unit**: Run `tune_unit` using calibrated_fixture
7. **Package Unit**: Execute `package_unit` to finalize product
8. **Deliver**: Submit product via `deliver` tool when all outputs are available

## Cautions
- Ensure all acceptance rule outputs are generated before submission
- Avoid redundant steps (e.g., form_core is already present)
- Monitor work unit consumption (24 available)
- Verify all outputs are in available_outputs before delivery
Current observations and environment feedback always override this skill.