# Calibrate Bench Direct Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) directly using the pre-existing treated core from starting_stock.

## Possible Strategies
1. Confirm `output:treat_core` is present via `inspect` (starting_stock guarantees this)
2. Execute `calibrate_bench` to generate the required output
3. Verify output availability with a post-processing `inspect`
4. Submit via `finish_work_order` as the target is a local order

## Retrieved Lessons
- **dependency-w01-r06**: Direct calibration path confirms `calibrate_bench` produces the required output without intermediates
- **dependency-w01-r02**: Treated core availability validates input prerequisites
- **dependency-w01-r09**: Submission via `finish_work_order` completes local orders optimally

## Execution Checklist
1. **Initial Verification**:  
   - Confirm `output:treat_core` is present in starting_stock (already guaranteed by task instruction)  
   - No other outputs exist (task states "all other processing has not been performed")  

2. **Core Calibration**:  
   - Execute `calibrate_bench` (requires 1 work unit)  
   - Verify output `output:calibrate_bench` appears in available_outputs  

3. **Final Submission**:  
   - Run `finish_work_order` to submit the calibrated fixture output  
   - Confirm submission succeeds (task requires this for completion)  

## Cautions
- **Input Dependency**: Assumes `output:treat_core` is present in starting_stock (task guarantees this)  
- **Tool Availability**: Requires `calibrate_bench` to be functional  
- **No Redundancy**: Cannot repeat `calibrate_bench` after success (single-use constraint)  
- **Resource Efficiency**: Uses 2 calls (1 calibration + 1 submission) within remaining 32 calls  

Current observations and environment feedback always override this skill.