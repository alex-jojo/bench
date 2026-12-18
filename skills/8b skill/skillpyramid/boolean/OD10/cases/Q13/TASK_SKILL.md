# Promotion Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered condition evaluation, defaulting to "No promotion" when no conditions are met.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if (a AND b) → "Double points"
2. Else check if (c AND d) → "CNY 20 off"
3. Else check if (e AND f) → "Free shipping"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use explicit condition ordering from sequential-condition-evaluator
- Validate default behavior when all conditions fail
- Ensure conditions use distinct facts without overlap

## Execution Checklist
1. Check if first order (a) and member status (b) are true → "Double points"
2. If not, check if app order (c) and subtotal ≥200 (d) → "CNY 20 off"
3. If not, check if store-brand item (e) and weekend order (f) → "Free shipping"
4. If all conditions fail, apply default "No promotion"

## Cautions
- Conditions must be evaluated in explicit order
- Requires accurate input for all six facts
- Default applies only when all conditions are false
- Ensure no overlapping fact usage between conditions

Current observations and environment feedback always override this skill.