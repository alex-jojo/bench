# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions and feedback.

## Possible Strategies
Evaluate the three conditions in sequence. The first true condition determines the promotion. If all are false, use the default.

## Retrieved Lessons
- Conditions are evaluated in order: (c OR d) → (e AND f) → default.
- Feedback rules out "Double points", suggesting the correct promotion is either "CNY 20 off" or "Free shipping".
- The subtotal (d) being ≥200 and store-brand item (e) being true may trigger promotions.

## Execution Checklist
1. Check if (c OR d) is true:
   - If true, select "Free shipping" (linked to d).
2. If (c OR d) is false, check if (e AND f) is true:
   - If true, select "CNY 20 off".
3. If all conditions are false, use "No promotion".

## Cautions
- Feedback rules out "Double points", but does not confirm between "CNY 20 off" and "Free shipping".
- Ensure conditions are evaluated in the correct order as per the task structure.
Current observations and environment feedback always override this skill.