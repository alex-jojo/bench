# Activated Joint Production Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly task to generate the activated joint output (output:activate_joint) using the pre-present treated core output.

## Possible Strategies
1. Verify if shaped joint output is available (from shape_joint)
2. If not, execute shape_joint first
3. Execute activate_joint to produce the target output
4. Submit via finish_work_order

## Retrieved Lessons
- From dependency-w04-r03: Activated joint production requires sequential steps, with activate_joint as the final step in the chain
- From product-assembly-workflow: Core/joint processing must follow ordered dependencies, with joint shaping preceding activation

## Execution Checklist
1. [Inspect] Check available_outputs for shaped joint (output:shape_joint)
2. If missing, [Run] shape_joint (requires no inputs, produces shaped joint)
3. [Run] activate_joint (requires shaped joint as input, produces activated joint)
4. [Submit] finish_work_order when output:activate_joint is available

## Cautions
- Do not repeat operations: Re-running shape_joint or activate_joint would scrap the workpiece
- Verify prerequisites: Always check available_outputs before executing processing steps
- Work unit constraints: Each processing step consumes 1 work unit (total 2 units needed for this workflow)
- Submission timing: Only submit after activate_joint has successfully completed

Current observations and environment feedback always override this skill.