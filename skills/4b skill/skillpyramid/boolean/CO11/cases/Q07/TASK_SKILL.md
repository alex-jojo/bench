# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label based on the file path structure using ordered condition evaluation.

## Possible Strategies
1. Split the path into components and check conditions in priority order: a → b → c → d → e
2. Prioritize conditions that directly match the path structure (e.g., payments directory, v2, models)
3. Use the first true condition to determine the team

## Retrieved Lessons
- Condition a (payments directory) takes precedence over other conditions
- Condition d (v2) and e (models) are checked only if earlier conditions fail
- The default team is @example/core when no conditions are met

## Execution Checklist
1. Split the path into components: ["sdk", "src", "payments", "v2", "custom", "models", "refund.py"]
2. Check condition a: Directory after sdk/src/ is "payments" → TRUE
3. Use @example/payments as the team (condition a is first true)

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e)
- Avoid redundant checks for conditions that are already satisfied
- The default team is only used when none of the conditions apply
- The filename ending in .py is not a determining factor for team assignment

Current observations and environment feedback always override this skill.