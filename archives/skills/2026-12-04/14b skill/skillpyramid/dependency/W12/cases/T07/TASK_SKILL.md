# Calibrate Bench Output Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing the calibrated fixture output (output:calibrate_bench) when prerequisites are already satisfied.

## Possible Strategies
1. Verify if shape_joint (prerequisite for calibrate_bench) is already available in starting_stock
2. If not, execute shape_joint using the joint-shaping station
3. Execute calibrate_bench using the fixture calibration station
4. Submit via finish_work_order when the target is met

## Retrieved Lessons
- **dependency-w12-r06**: Confirms the sequence activate_joint → shape_joint → calibrate_bench is required for fixture calibration output, even when activate_joint is pre-present
- **dependency-w12-r03**: Demonstrates direct tool execution when target matches tool output and prerequisites are satisfied

## Execution Checklist
1. [Inspect] Check if shape_joint output is already available in starting_stock
2. [If missing] Execute shape_joint (joint-shaping station) to produce output:shape_joint
3. Execute calibrate_bench (fixture calibration station) to produce output:calibrate_bench
4. [Inspect] Confirm output:calibrate_bench is available
5. Submit via finish_work_order when target is met

## Cautions
- Do not assume calibrate_bench can bypass shape_joint even if activate_joint is pre-present
- Verify workpiece status after each step to avoid irreversible failure
- Ensure submission only occurs after successful calibrate_bench execution
- Resource constraints (24 work units, 32 calls) allow full execution of required steps

Current observations and environment feedback always override this skill.