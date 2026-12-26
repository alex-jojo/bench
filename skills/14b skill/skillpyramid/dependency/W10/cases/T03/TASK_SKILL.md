# Shaped Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-output-generation: Generate the shaped joint output (`output:shape_joint`) from unprocessed stock.

## Possible Strategies
Directly execute the joint-shaping station (`shape_joint`) since no prerequisites are indicated in the starting stock. This aligns with the observed pattern in dependency-w10-r04 when the required input (`output:activate_joint`) is implicitly assumed to be available through prior steps.

## Retrieved Lessons
- **dependency-w10-r03**: Confirms joint processing is a valid path for generating joint-related outputs.
- **dependency-w10-r04**: Matches target output requirements for `output:shape_joint` when the required input (`output:activate_joint`) is assumed to be available.
- **manufacturing-workflow-sequential-processing**: Confirms ordered execution pattern for manufacturing tasks.

## Execution Checklist
1. **Verify starting stock**: Confirm no prior processing has been performed on the supplied stock.
2. **Execute joint-shaping station**: Run the `shape_joint` tool to produce `output:shape_joint`.
3. **Confirm shaped joint output**: Use inspection to verify `output:shape_joint` is available in `available_outputs`.
4. **Submit completion**: Use `finish_work_order` to confirm the target is met.

## Cautions
- Ensure no prior operations are mistakenly assumed (e.g., `output:activate_joint` may not be available).
- Verify work units are sufficient for processing (minimum 1 unit for `shape_joint`).
- Do not repeat operations after successful completion (repetition scrapps the workpiece).

Current observations and environment feedback always override this skill.