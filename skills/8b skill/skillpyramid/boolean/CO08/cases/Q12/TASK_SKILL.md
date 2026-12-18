# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. Split the file path into directory components
2. Check if the path matches condition a (payments directory)
3. Check if the path matches condition b (tests directory)
4. Check if any directory matches condition c/d/e (generated/v2/models)
5. Check if filename matches condition f (.py extension)
6. Map the first true condition to the corresponding team

## Retrieved Lessons
- Use hierarchical condition checking with directory patterns and filename rules
- Conditions must be evaluated in strict order
- Default mapping applies only when all conditions fail
- Directory components must be checked at any depth for c/d/e

## Execution Checklist
- Split the path into components: sdk, src, orders, v1, custom, models, dispatch.py
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → false
- Check if path starts with sdk/tests/ → false
- Check for directory components: 
  - generated? → no
  - v2? → no
  - models? → yes (found in 'models' directory)
- Assign team @example/quality based on condition e

## Cautions
- Conditions must be evaluated in strict order
- Default mapping applies only when all conditions fail
- Directory components must be checked at any depth for c/d/e

Current observations and environment feedback always override this skill.