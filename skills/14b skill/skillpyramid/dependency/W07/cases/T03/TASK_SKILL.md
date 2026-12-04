# Shaped Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step manufacturing of the shaped joint output (`output:shape_joint`) when starting from unprocessed stock.

## Possible Strategies
Directly execute the joint-shaping station (`shape_joint`) to produce the required output, as no prior operations are indicated in the starting stock. Verify output availability via inspection before submission.

## Retrieved Lessons
- **dependency-w07-r03**: Confirms that some operations (like `activate_joint`) can be executed directly from unprocessed stock without prerequisites.
- **dependency-w07-r04**: Demonstrates that `shape_joint` can be executed directly if the required input (`output:activate_joint`) is present in starting stock.
- **sequential-manufacturing-workflow-with-prerequisites**: Highlights the need to verify implicit dependencies, though this case suggests no prerequisites are required for `shape_joint` when starting from unprocessed stock.

## Execution Checklist
1. **Check starting_stock**: Confirm no prior operations have been performed (as stated in the task).
2. **Run `shape_joint`**: Execute the joint-shaping station to produce `output:shape_joint`.
3. **Inspect available_outputs**: Verify that `output:shape_joint` is present and no errors occurred.
4. **Submit via `finish_work_order`**: Confirm the target is met and end the work order.

## Cautions
- Avoid assuming hidden prerequisites (e.g., `activate_joint`) unless explicitly required by the task context or inspection results.
- Ensure `shape_joint` is the only operation needed for this target to minimize calls and work units.
- If inspection reveals missing prerequisites, adapt the workflow accordingly (e.g., add `activate_joint` if required).

Current observations and environment feedback always override this skill.