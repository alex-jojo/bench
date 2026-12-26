# Product-Vela Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the shaped joint and calibrated fixture outputs required for product-Vela acceptance using pre-existing activated joint and treated core from starting stock.

## Possible Strategies
1. Leverage existing activated joint (output:activate_joint) to shape the joint (output:shape_joint)
2. Calibrate the bench (output:calibrate_bench) to generate the required fixture output
3. Submit the completed product via finish_work_order when both required outputs are available

## Retrieved Lessons
- **dependency-w06-r06**: Confirms shape_joint and calibrate_bench are sufficient for product-vela acceptance
- **reuse-shape-joint**: Requires activate_joint as prerequisite for joint shaping
- **dependency-w06-r02**: Demonstrates direct processing of treated_core to form_core when available

## Execution Checklist
1. Verify starting_stock contains output:activate_joint and output:treat_core
2. Execute shape_joint using activate_joint (output:shape_joint)
3. Inspect available_outputs to confirm shape_joint is complete
4. Run calibrate_bench to produce output:calibrate_bench
5. Inspect available_outputs to confirm calibrate_bench is complete
6. Submit product via finish_work_order when both shape_joint and calibrate_bench are available

## Cautions
- Requires exact starting_stock components (activate_joint and treat_core) to be present
- Single-use operations: Repeating any completed step will scrap the workpiece
- Must complete both shape_joint and calibrate_bench before submission
- Inspect after each critical step to validate intermediate state compliance
- Work_units and calls are limited - optimize step ordering to stay within constraints

Current observations and environment feedback always override this skill.