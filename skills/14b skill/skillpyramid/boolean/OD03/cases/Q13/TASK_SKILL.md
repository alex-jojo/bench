# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order using six binary facts (a-f) and three ordered conditions with a default fallback.

## Possible Strategies
1. Check if any of the three ordered conditions are met using the binary facts
2. Select the first applicable promotion option from the conditions
3. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- promotion-evaluation-logic: Core logic for evaluating conditions with six binary facts and default fallback
- OD-od03-h16: Handles membership/status checks and confirms default fallback when multiple facts are false
- OD-od03-h07: Evaluates order channel and subtotal, showing how false facts eliminate conditions
- OD-od03-h02: Processes website channel specifics and confirms condition prioritization

## Execution Checklist
1. Verify all six binary facts (a-f) are false:
   - a = false (prior_completed_orders = 2)
   - b = false (membership_status = "Regular customer")
   - c = false (order_channel = "Website")
   - d = false (subtotal < CNY 200)
   - e = false (product_brands = "Third-party brands only")
   - f = false (order_day = "Wednesday")
2. Confirm no conditions can be true since all facts are false
3. Apply the default promotion "No promotion" as no conditions are met

## Cautions
- All six facts must be uniquely used across conditions (none reused)
- Condition order determines priority (earlier conditions override later ones)
- Default "No promotion" applies only when all conditions fail
- Ensure no assumptions about condition mappings beyond what's specified

Current observations and environment feedback always override this skill.