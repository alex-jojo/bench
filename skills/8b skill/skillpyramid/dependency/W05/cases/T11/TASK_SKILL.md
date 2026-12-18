# Product Delivery with Core Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-existing treated and formed cores, following required processing steps.

## Possible Strategies
1. Confirm core prerequisites (treated_core, formed_core) are already available
2. Generate required outputs in sequence: activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver

## Retrieved Lessons
- **dependency-w05-r08**: Core formation sequence requires treat_core (already present), shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, and deliver.
- **treat-core-formation**: Treated core is already in starting stock, so skip treat_core step.
- **dependency-w05-r11**: Formed core is already present, so skip form_core step.
- **dependency-w05-r09**: Packaging (package_unit) is required before delivery.

## Execution Checklist
1. **Check Prerequisites**: Confirm `output:treat_core` and `output:form_core` are available from starting stock.
2. **Activate Joint**: Run `activate_joint` (1 work unit) to produce `output:activate_joint`.
3. **Shape Joint**: Run `shape_joint` (1 work unit) to produce `output:shape_joint`.
4. **Assemble Unit**: Run `assemble_unit` (1 work unit) requiring `output:shape_joint` and `output:activate_joint`.
5. **Calibrate Bench**: Run `calibrate_bench` (1 work unit) with no additional prerequisites.
6. **Tune Unit**: Run `tune_unit` (1 work unit) requiring `output:assemble_unit` and `output:calibrate_bench`.
7. **Package Unit**: Run `package_unit` (1 work unit) requiring all prior outputs.
8. **Deliver**: Run `deliver` (0 work units) after all outputs are available.

## Cautions
- Ensure all processing steps are completed before submission; missing prerequisites will fail operations.
- Work units are limited (24 available), so prioritize critical steps first.
- If any step fails, inspect available_outputs and retry missing prerequisites.
- The `deliver` tool requires all outputs except `treat_core` and `form_core` (already present).