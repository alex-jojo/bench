# Shaped Joint Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for shaped joint (output:shape_joint) when starting_stock contains no prior processing

## Possible Strategies
Execute the shape_joint tool directly since no prerequisites are indicated in the starting_stock. Confirm output availability via inspection and submit when achieved.

## Retrieved Lessons
- direct-tool-execution: Execute a single tool to produce its output directly without prerequisites
- dependency-w01-r03: Use direct tool execution for joint activation when prerequisites are unnecessary
- dependency-w01-r12: Shaped Joint Production Prerequisites (Revised) indicates no prior operations are needed

## Execution Checklist
1. Verify starting_stock contains no prior processing operations (confirmed by task instruction)
2. Check work_units availability (minimum 1 required for shape_joint execution)
3. Execute shape_joint tool to produce output:shape_joint
4. Use inspect to confirm output:shape_joint is available in available_outputs
5. Submit via finish_work_order when output:shape_joint is confirmed

## Cautions
- Ensure no hidden prerequisites exist in the starting_stock (explicitly stated as "No listed processing operation has been performed")
- Verify work_units are sufficient before execution (current work_units: 24)
- Avoid repeating operations that would scrap the workpiece (single-use processing)

Current observations and environment feedback always override this skill.