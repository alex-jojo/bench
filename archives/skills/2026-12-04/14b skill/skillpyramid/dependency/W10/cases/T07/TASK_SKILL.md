# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` tuning-station output when foundational core and assembly prerequisites are already present in the starting stock.

## Possible Strategies
Directly execute the tuning station operation since required core outputs are pre-present in starting_stock, then submit the result.

## Retrieved Lessons
- dependency-w10-r07: Shows tuning-station output requires prerequisite delegation
- core-formation-and-assembly-prerequisites: Establishes core outputs as foundational requirements
- dependency-w10-r16: Demonstrates tuning-station output production with reused prerequisites

## Execution Checklist
1. Verify `output:form_core` and `output:treat_core` are available in starting_stock
2. Run `tune_unit` tool to produce `output:tune_unit`
3. Use `finish_work_order` to submit the completed product

## Cautions
- Ensure no prior processing steps are missing
- Confirm work_units are sufficient for processing
- Avoid redundant operations that would scrap the workpiece

Current observations and environment feedback always override this skill.