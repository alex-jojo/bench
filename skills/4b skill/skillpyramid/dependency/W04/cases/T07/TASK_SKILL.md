# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:activate_joint` by leveraging pre-existing starting stock (treated core, calibrated fixture) and execute the joint-activation station process.

## Possible Strategies
1. Directly use the `activate_joint` tool to produce the required output, as the starting stock provides necessary prerequisites.
2. Confirm all required inputs are available (calibrated fixture from starting stock, treated core from starting stock).
3. Submit the completed product via `finish_work_order` after successful activation.

## Retrieved Lessons
- `activate_joint` directly generates the required output when prerequisites are met (calibrated fixture, treated core).
- Sequential core-activation workflows (dependency-w04-r03) confirm that `activate_joint` is a standalone step when inputs are pre-supplied.

## Execution Checklist
1. **Check prerequisites**: Ensure `calibrate_bench` (calibrated fixture) and `treat_core` are available in starting stock.
2. **Execute `activate_joint`**: Run the joint-activation station to produce `output:activate_joint`.
3. **Verify output**: Confirm `output:activate_joint` is in `available_outputs` via `inspect` (optional but recommended).
4. **Submit via `finish_work_order`**: Use the specified submission tool to end the work order after successful activation.

## Cautions
- **Missing prerequisites**: If `activate_joint` fails (e.g., due to missing inputs), the workpiece is scrapped. Ensure all required inputs (calibrated fixture, treated core) are present.
- **Single-use processing**: Once `activate_joint` is executed, it cannot be repeated. Use work units wisely.
- **Submission timing**: Only submit after the output is confirmed in `available_outputs` to avoid rejection.
- **Environment feedback**: Current observations override this skill; adapt steps if unexpected outputs or constraints arise.