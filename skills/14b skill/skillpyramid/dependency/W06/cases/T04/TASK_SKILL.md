# Shaped Joint Production Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Production of shaped joint output (output:shape_joint) when starting stock contains no prior processing

## Possible Strategies
Directly execute the joint-shaping station to produce the required shaped joint output, then submit the result. This leverages the fact that the required output can be produced without intermediate steps when starting stock is unprocessed.

## Retrieved Lessons
- dependency-w06-r04: Confirmed that shape_joint can be executed directly when starting stock contains no prior processing, without requiring intermediate steps like calibration or core treatment
- dependency-w06-r03: Contextual understanding of joint processing workflows, though not directly applicable to this specific target

## Execution Checklist
1. Confirm starting_stock contains no prior processing operations
2. Execute `shape_joint` tool to produce the required shaped joint output
3. Use `inspect` to verify output:shape_joint is available in available_outputs
4. Submit via `finish_work_order` once output is confirmed

## Cautions
- Ensure no prior processing operations are mistakenly repeated (would scrap workpiece)
- Verify output availability before submission to avoid failed deliveries
- Respect single-use processing constraints (repeating operations will fail)

Current observations and environment feedback always override this skill.