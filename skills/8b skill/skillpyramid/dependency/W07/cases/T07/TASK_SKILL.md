# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core/joint processing, assembly, tuning, and packaging steps using pre-supplied treated/formed cores and activated joint.

## Possible Strategies
1. Execute joint shaping using available activated joint
2. Assemble unit with formed core and shaped joint
3. Tune assembled unit for quality compliance
4. Package completed unit for delivery
5. Submit final product using designated delivery tool

## Retrieved Lessons
- **Core/ Joint Preparation**: Use `shape_joint` when activated joint is available (dependency-w07-r04)
- **Sequential Processing**: Follow form_core → shape_joint → assemble_unit → tune_unit sequence (product-nova-acceptance)
- **Resource Management**: Reserve work units for critical steps (dependency-w07-r19)
- **Submission Protocol**: Use `deliver` tool for final acceptance (initial observation)

## Execution Checklist
- Confirm `shape_joint` can be executed (activated_joint present)
- Run `shape_joint` (1 work unit)
- Verify `assemble_unit` prerequisites (formed_core + shaped_joint)
- Run `assemble_unit` (1 work unit)
- Execute `tune_unit` (1 work unit)
- Run `package_unit` (1 work unit)
- Use `deliver` to submit final product (0 work units)

## Cautions
- Missing prerequisites will scrap the workpiece
- Resource limits (24 work units, 32 calls) must be respected
- Calibration is not required for this delivery workflow
- Submission must use `deliver` tool, not `finish_work_order`

Current observations and environment feedback always override this skill.