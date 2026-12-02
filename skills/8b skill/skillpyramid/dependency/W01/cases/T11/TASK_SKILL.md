# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially processing required outputs and submitting via the deliver tool.

## Possible Strategies
1. Process activate_joint to create activated joint
2. Process shape_joint to create shaped joint
3. Assemble unit using assemble_unit
4. Tune unit using tune_unit
5. Package unit using package_unit
6. Submit final product via deliver tool

## Retrieved Lessons
- Use direct-single-output-processing for each step when prerequisites are met
- Verify outputs through inspection after each processing step
- Ensure all required outputs are completed before delivery

## Execution Checklist
1. Run `activate_joint` to produce activated joint (consumes 1 work unit)
2. Run `shape_joint` to produce shaped joint (consumes 1 work unit)
3. Run `assemble_unit` to produce assembly-station output (consumes 1 work unit)
4. Run `tune_unit` to produce tuning-station output (consumes 1 work unit)
5. Run `package_unit` to produce packaging-station output (consumes 1 work unit)
6. Use `inspect` to verify all outputs are available
7. Use `deliver` to submit final product for delivery acceptance

## Cautions
- Monitor remaining work units (minimum 5 required for 5 processing steps)
- Verify each output appears in available_outputs after processing
- Ensure no missing prerequisites for sequential steps
- Use inspect after each processing step to confirm success
- Submit via deliver tool as specified in submission_tool