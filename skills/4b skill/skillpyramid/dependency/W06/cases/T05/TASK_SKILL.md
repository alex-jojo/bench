# Tune-Station Output Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the tuning-station processing workflow to generate the required `output:tune_unit` when all prerequisite outputs are available in the starting stock.

## Possible Strategies
Follow the sequential core-processing schema to ensure all required steps are completed in order. Validate that the starting stock contains the necessary inputs (assembly-station, treated core, formed core, shaped joint, activated joint) before initiating the tuning-station process.

## Retrieved Lessons
- **sequential-core-processing-schema**: Ensure strict sequential dependency between processing steps.
- **sequential-core-processing-workflow**: Execute steps in the order: treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit.
- **dependency-w06-r08**: Confirm that `calibrate_bench` is explicitly required for product qualification, even if not in the starting stock.

## Execution Checklist
1. **Check Prerequisites**: Confirm that `output:assemble_unit`, `output:treat_core`, `output:form_core`, `output:shape_joint`, and `output:activate_joint` are present in the starting stock.
2. **Run Tuning-Station Process**: Execute `tune_unit` to generate the required output.
3. **Submit Product**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Ensure all prerequisites are available before executing `tune_unit`; missing inputs will scrap the workpiece.
- Monitor work units to avoid insufficient resources for processing steps.
- If `calibrate_bench` is not in the starting stock, it must be executed as part of the workflow to meet qualification requirements.
- Do not repeat completed operations; single-use processing prevents retries.