# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-nova by executing core/joint processing, assembly, and tuning operations using pre-supplied activated joint and treated core outputs.

## Possible Strategies
1. Execute joint shaping and activation using available activated joint (no additional processing needed)
2. Perform core forming and treatment (already supplied in starting stock)
3. Assemble components using assembly station
4. Tune the assembled unit for final compliance
5. Submit completed product-nova via designated submission tool

## Retrieved Lessons
- **Core Preparation**: Use pre-supplied treated_core (no additional processing required) and form_core (already available in starting stock)
- **Joint Processing**: Shaped_joint and activated_joint are already available in starting stock (no processing needed)
- **Assembly Sequence**: Assemble_unit must follow joint processing and precede tuning_unit
- **Submission Requirements**: Must use finish_work_order for product acceptance, requiring all intermediate outputs

## Execution Checklist
1. Confirm activated_joint and treat_core are available in starting_stock (already confirmed)
2. Execute shape_joint to produce shaped_joint output (already available)
3. Execute assemble_unit to create assembly-station output
4. Execute tune_unit to generate tuning-station output
5. Verify all required outputs (assemble_unit, tune_unit) are in available_outputs via inspect
6. Submit completed product-nova using finish_work_order

## Cautions
- Ensure all processing steps are executed in correct order to avoid workflow errors
- Monitor remaining work_units (24 available) and calls (32 remaining) to avoid exceeding limits
- Do not omit tune_unit as it is required for product-nova acceptance
- Use finish_work_order for submission, not deliver (as specified in context)
- Verify outputs through inspect before proceeding to next step