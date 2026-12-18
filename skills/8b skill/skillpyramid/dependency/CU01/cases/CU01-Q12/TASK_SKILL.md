# Preview and Print Direct Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete work orders requiring Preview and Print readiness when both components are already available in starting_stock.

## Possible Strategies
1. Verify preview_ready and print_ready are in starting_stock
2. Submit immediately since no installations are needed

## Retrieved Lessons
- dependency-cu01-cu01-r08: Avoid unnecessary installations when required outputs are already present
- dependency-cu01-cu01-r06: Confirm prerequisites before installing components (not needed here)
- dependency-cu01-cu01-r13: Validate dependency sequences (not required for direct submission)

## Execution Checklist
1. Inspect available_outputs to confirm preview_ready and print_ready are present
2. Check starting_stock contains both required outputs
3. Execute submit_installation when all required outputs are confirmed available

## Cautions
- Assumes required outputs are already present in starting_stock
- No installation steps needed for this scenario
- Submission must occur before work_units are exhausted
- Verify available_outputs explicitly before submission

Current observations and environment feedback always override this skill.