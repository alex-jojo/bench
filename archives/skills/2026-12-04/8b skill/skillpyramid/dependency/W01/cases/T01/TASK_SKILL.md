# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:calibrate_bench` by directly executing the calibration tool when the treated core is available in starting stock.

## Possible Strategies
1. Verify treated core is present in starting stock (confirmed by task instruction)
2. Execute `calibrate_bench` tool to produce calibrated fixture output
3. Inspect available_outputs to confirm completion
4. Submit work order using `finish_work_order`

## Retrieved Lessons
- **dependency-w01-r06**: Direct single-output processing for calibrated fixture requires no prerequisites beyond available treated core
- **direct-single-output-processing**: Execute dedicated tool (`calibrate_bench`) for single-output production when no additional inputs are required

## Execution Checklist
- [ ] Confirm `treated_core` is present in starting stock (task instruction confirms this)
- [ ] Execute `calibrate_bench` tool to produce `output:calibrate_bench`
- [ ] Use `inspect` to verify `output:calibrate_bench` appears in `available_outputs`
- [ ] Submit completed work order using `finish_work_order`

## Cautions
- Ensure no additional prerequisites exist beyond the available treated core
- Avoid unnecessary processing steps since this is a direct single-output task
- Verify `calibrate_bench` tool is available in current action space before execution

Current observations and environment feedback always override this skill.