# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the calibrated fixture output (`output:calibrate_bench`) directly using the pre-existing activated joint from starting stock, then submit the completed output.

## Possible Strategies
1. Confirm the activated joint is available via inspection
2. Execute the calibrate_bench processing tool to produce the target output
3. Verify the output is available through inspection
4. Submit the completed workpiece using the designated submission tool

## Retrieved Lessons
- **Direct Calibration Path**: When `output:calibrate_bench` is the target and `output:activate_joint` is present in starting stock, calibrating the bench directly produces the required output without intermediate steps (dependency-w01-r06).
- **Submission via `finish_work_order`**: The task requires using `finish_work_order` for submission when the target output is achieved (dependency-w01-r06).
- **Inspection as Validation**: Initial inspection confirms no pre-existing outputs except the activated joint, while post-processing inspection verifies the calibrated fixture output is available (dependency-w01-r06).

## Execution Checklist
1. **Confirm Activated Joint Availability**  
   - Use `inspect` to verify `output:activate_joint` is present from starting stock  
   - *No action required if starting stock explicitly states it is present*

2. **Calibrate the Bench**  
   - Execute `calibrate_bench` to produce `output:calibrate_bench`  
   - *Requires 1 work unit*

3. **Verify Calibration Output**  
   - Use `inspect` to confirm `output:calibrate_bench` is now available  
   - *Must complete before submission*

4. **Submit Final Output**  
   - Use `finish_work_order` to submit the calibrated fixture output  
   - *No work units required for submission*

## Cautions
- **No Intermediate Steps Needed**: The workflow assumes no additional processing is required since the activated joint is already present  
- **Single-Use Constraint**: Repeating `calibrate_bench` or any completed operation will scrap the workpiece  
- **Resource Management**: This sequence uses 2 work units (1 for calibration) and 3 calls (2 inspections + 1 calibration + 1 submission)  
- **Submission Requirement**: Failure to use `finish_work_order` will leave the workpiece unsubmitted, violating the task's acceptance rule  

Current observations and environment feedback always override this skill.