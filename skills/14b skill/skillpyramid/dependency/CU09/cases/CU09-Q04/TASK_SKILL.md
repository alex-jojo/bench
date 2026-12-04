# Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) as the sole required output when prerequisites are already satisfied

## Possible Strategies
Directly install the Print component using the install_print tool, then submit once the required output is ready. Reuse existing components from starting_stock to avoid redundant work.

## Retrieved Lessons
- From "sequential-component-installation-pattern": Verify prerequisites through inspection before installing components, and reuse existing outputs to minimize calls.
- From "dependency-cu09-cu09-r08": Submit immediately when the required output is ready to avoid unnecessary work-unit expenditure.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs and remaining resources
2. **Verify** that print_ready is not already in available_outputs
3. **Install Print** using install_print (consumes 1 work unit and 1 call)
4. **Submit** using submit_installation once print_ready is confirmed in available_outputs (costs 0 work units and 1 call)

## Cautions
- Avoid installing redundant components not required for print_ready
- Ensure no hidden prerequisites for Print exist (inspect if uncertainty persists)
- Submit only after print_ready is explicitly confirmed to avoid voiding the image

Current observations and environment feedback always override this skill.