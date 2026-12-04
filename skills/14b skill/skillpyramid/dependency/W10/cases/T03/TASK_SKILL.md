# Shaped Joint Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing `output:shape_joint` when no prior processing exists on the starting stock.

## Possible Strategies
1. Directly execute `shape_joint` if no prerequisites are required (as suggested by similar direct production patterns)
2. Follow prerequisite sequence `activate_joint` → `shape_joint` if joint activation is required (based on observed dependencies)

## Retrieved Lessons
- dependency-w10-r12: "Activate Joint Before Shaping" - Confirms that `activate_joint` must be completed before attempting `shape_joint` when the workpiece lacks `output:activate_joint`
- dependency-w10-r03: "Direct Joint Activation for Target Output" - Demonstrates direct production patterns for joint-related outputs

## Execution Checklist
1. Verify starting_stock has no prior processing (confirmed by "No listed processing operation has been performed on the supplied stock")
2. Check if `output:activate_joint` is available (via `inspect` if needed)
3. If missing, execute `activate_joint` first (single-use operation)
4. Execute `shape_joint` to produce required output
5. Confirm output availability through inspection
6. Submit via `finish_work_order` when target output is present

## Cautions
- Always verify if `activate_joint` is a hidden prerequisite despite starting_stock claims
- Ensure no work-unit exhaustion occurs during processing
- Confirm submission tool (`finish_work_order`) matches the target output type
- Repeating failed operations will permanently scrap the workpiece

Current observations and environment feedback always override this skill.