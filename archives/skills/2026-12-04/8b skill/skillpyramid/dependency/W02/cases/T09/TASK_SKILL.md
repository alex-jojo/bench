# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute core formation, joint shaping/activation, calibration, assembly, treatment, tuning, packaging, and final delivery in a validated sequence to produce and deliver a qualified product.

## Possible Strategies
1. Validate starting stock and acceptance rules using sequential-prerequisite-validation
2. Execute operations in dependency order: treat_core → form_core → shape_joint → activate_joint → calibrate_bench → assemble_unit → tune_unit → package_unit
3. Perform intermediate inspections to confirm processing completion
4. Submit via deliver when all required outputs are available

## Retrieved Lessons
- **Sequential Prerequisite Validation**: Enforces strict order enforcement and dependency validation (from sequential-prerequisite-validation)
- **Core Preparation Sequence**: treat_core → form_core → shape_joint → activate_joint (from dependency-w02-r10)
- **Calibration and Assembly**: calibrate_bench must precede assemble_unit (from dependency-w02-r10)
- **Tuning Requirement**: tune_unit is required after assembly (from dependency-w02-r10)
- **Submission Tool**: Use deliver for final product delivery (from task_instruction)

## Execution Checklist
1. **Prerequisite Validation**: Confirm starting_stock has no pre-processed outputs
2. **Core Treatment**: Run `treat_core` (consumes 1 work unit)
3. **Core Formation**: Run `form_core` (consumes 1 work unit)
4. **Joint Shaping**: Run `shape_joint` (consumes 1 work unit)
5. **Joint Activation**: Run `activate_joint` (consumes 1 work unit)
6. **Fixture Calibration**: Run `calibrate_bench` (consumes 1 work unit)
7. **Unit Assembly**: Run `assemble_unit` (consumes 1 work unit)
8. **Unit Tuning**: Run `tune_unit` (consumes 1 work unit)
9. **Packaging**: Run `package_unit` (consumes 1 work unit)
10. **Final Inspection**: Use `inspect` to confirm all outputs are available
11. **Product Delivery**: Use `deliver` to submit the completed product

## Cautions
- **Strict Order Enforcement**: Rearranging steps causes prerequisite failures
- **No Parallel Execution**: Dependent operations must execute sequentially
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Resource Management**: 8 work units are consumed (24 available)
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence
- **Single Submission**: Only one delivery attempt allowed; repeated submissions scrap the workpiece