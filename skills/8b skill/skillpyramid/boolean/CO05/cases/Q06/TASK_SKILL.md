# File Ownership Classification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions to map to team ownership rules.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in order: 
   - a) Payments directory (immediately after sdk/src or sdk/tests)
   - b) Tests directory (path starts with sdk/tests/)
   - c/d/e) Generated/v2/models directories (any depth)
3. Apply default if no conditions match

## Retrieved Lessons
- When a path contains 'models' (condition e), the team is @example/core (CO-co05-h18)
- Paths starting with 'sdk/tests/' (condition b) map to @example/quality (CO-co05-h13)
- The default team is @example/core when no conditions apply (CO-co05-h02)

## Execution Checklist
- Split path into components: sdk/src/orders/v1/custom/models/dispatch.py → [sdk, src, orders, v1, custom, models, dispatch.py]
- Check condition a: Directory after sdk/src is 'orders' (not 'payments') → false
- Check condition b: Path does not start with sdk/tests/ → false
- Check condition e: Contains 'models' directory → true
- Apply team @example/core for condition e

## Cautions
- Conditions are evaluated in strict order (a > b > c/d/e)
- Filename extensions (.py) are not part of the conditions
- The presence of 'generated' or 'v2' directories also trigger @example/core

Current observations and environment feedback always override this skill.