# Shape Joint Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct output production for shaped joint (output:shape_joint) when starting stock contains no prior processing.

## Possible Strategies
Directly invoke the joint-shaping station to produce the required shaped joint output, as no prior processing steps are indicated in the starting stock.

## Retrieved Lessons
- dependency-w05-r04: Suggests shaping requires activated joint, but starting stock has no prior processing
- dependency-w05-r01: Confirms no prior processing operations have been performed
- dependency-w05-r03: Highlights processing requirements for joint outputs

## Execution Checklist
1. Use `inspect` to confirm starting stock contains no prior operations
2. Execute `shape_joint` to produce required output:shape_joint
3. Use `inspect` to verify output availability
4. Submit via `finish_work_order` when target is met

## Cautions
- Avoid redundant operations if starting stock already contains shaped joint
- Ensure work units are sufficient for processing (minimum 1 unit required)
- Verify submission tool matches target requirements (finish_work_order for output:shape_joint)

Current observations and environment feedback always override this skill.