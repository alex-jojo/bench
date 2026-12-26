# Calibrate Bench Direct Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step calibration for producing the calibrated fixture output (output:calibrate_bench) when prerequisites are already satisfied.

## Possible Strategies
Direct execution of calibrate_bench is possible if all prerequisites are already met. However, based on retrieved skills, prerequisites like assemble_unit and shape_joint may be required. Verify availability of these outputs before proceeding.

## Retrieved Lessons
- **dependency-w08-r15**: Bench calibration requires assemble_unit to be completed before calibrate_bench. This is inferred from a failure where calibrate_bench triggered a missing_processing_prerequisite error despite unrelated outputs being present.
- **dependency-w08-r06**: A successful trajectory involved executing shape_joint → assemble_unit → calibrate_bench in sequence to achieve the target output.
- **dependency-w08-r03**: Direct activation of target outputs is possible when no prior processing is required, but this applies only to specific cases like activate_joint.

## Execution Checklist
1. **Verify Prerequisites**: Check if shape_joint and assemble_unit are already present in available_outputs. If not, execute them first.
2. **Execute Calibrate Bench**: Run calibrate_bench to produce the required output. Ensure work_units ≥ 1 before execution.
3. **Inspect Output**: Use inspect to confirm output:calibrate_bench is available and no errors occurred.
4. **Submit Work Order**: Use finish_work_order to submit the completed workpiece.

## Cautions
- Do not assume hidden prerequisites for calibrate_bench; verify via inspect.
- Ensure work_units ≥ 1 before executing calibrate_bench to avoid failed attempts.
- Confirm output:calibrate_bench is not already present to avoid scrapping the workpiece.
- If prerequisites like shape_joint or assemble_unit are missing, execute them first to avoid errors.

Current observations and environment feedback always override this skill.