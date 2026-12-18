# Calibrate Bench Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output by directly calibrating the bench using available formed core and shaped joint from starting stock.

## Possible Strategies
Directly execute the calibrate_bench tool once prerequisites (formed core and shaped joint) are confirmed.

## Retrieved Lessons
- dependency-w07-r15: Calibrate Bench Prerequisites (requires formed core and shaped joint)
- dependency-w07-r06: Calibrated Fixture Production via Sequential Processing (confirms that shape_joint is a prerequisite for calibrate_bench)

## Execution Checklist
1. **Inspect**: Verify that `output:form_core` and `output:shape_joint` are available in `available_outputs`.
2. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
3. **Submit**: Use `finish_work_order` to submit the calibrated fixture output.

## Cautions
- Assumes `output:form_core` and `output:shape_joint` are available; verify through inspection before processing.
- If prerequisites are missing, the calibrate_bench step will fail, leading to a permanent workpiece scrap.

Current observations and environment feedback always override this skill.