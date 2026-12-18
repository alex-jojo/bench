# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova using pre-existing treated core stock and execute required processing steps in sequence.

## Possible Strategies
1. Confirm treated core availability from starting stock
2. Execute core assembly using available tools
3. Perform necessary calibration and tuning
4. Complete packaging operations
5. Submit qualified product-nova for acceptance

## Retrieved Lessons
- **Core Formation**: Use `form_core` directly from existing `treat_core` stock (dependency-w07-r02)
- **Joint Processing**: Sequentially activate and shape joints (dependency-w07-r07)
- **Assembly Requirements**: Assemble unit using activated joint and shaped joint (dependency-w07-r07)
- **Tuning**: Finalize functionality with `tune_unit` (dependency-w07-r07)
- **Submission**: Use `finish_work_order` for product-nova acceptance (dependency-w07-r07)

## Execution Checklist
1. **Confirm Treated Core**: Verify `treat_core` is available in starting stock
2. **Form Core**: Execute `form_core` to produce `output:form_core` (requires `treat_core`)
3. **Activate Joint**: Run `activate_joint` to generate `output:activate_joint`
4. **Shape Joint**: Execute `shape_joint` to create `output:shape_joint`
5. **Assemble Unit**: Perform `assemble_unit` using `form_core` and shaped joint outputs
6. **Tune Unit**: Run `tune_unit` to finalize functional readiness
7. **Inspect**: Verify all required outputs are available in `available_outputs`
8. **Submit**: Use `finish_work_order` to submit qualified product-nova

## Cautions
- Ensure all processing steps are executed in correct order
- Monitor work unit consumption to avoid premature resource exhaustion
- Verify each operation's output before proceeding to next step
- Do not repeat completed operations or use missing prerequisites
- Confirm `finish_work_order` is the correct submission tool for product-nova