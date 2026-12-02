# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if membership status (b) is true and is the first true condition. If so, apply "Double points".
2. Check if first order (a), app (c), and subtotal ≥ 200 (d) are all true and evaluated first. If so, apply "CNY 20 off".
3. Check if subtotal (d) is true and no higher-priority condition is met. If so, apply "Double points".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- "double-points-membership-first-condition": Prioritizes membership status (b) as the first true condition for "Double points".
- "cny-20-off-first-condition": Applies "CNY 20 off" when a, c, and d are true and evaluated first.
- "OD-od09-h19": Applies "Double points" when d is true and no higher-priority condition is met.

## Execution Checklist
1. **Check membership status (b):** Is the customer a member? (True in this case)
   - If true and is first true condition, apply "Double points".
2. **Check first order (a):** Is this the customer's first order? (False in this case)
   - If true, proceed to check app (c) and subtotal (d).
3. **Check app usage (c):** Was the order placed via the app? (True in this case)
   - If true, check subtotal (d).
4. **Check subtotal (d):** Is the subtotal ≥ CNY 200? (True in this case)
   - If true and no higher-priority condition (a, c, e) is met, apply "Double points".
5. **Check weekend order (f):** Is the order placed on Saturday or Sunday? (False in this case)
   - If true, apply "Free shipping".
6. **Default:** If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order: membership (b) > first order (a) > app (c) > subtotal (d) > weekend (f).
- Membership status (b) takes precedence over app (c) and subtotal (d) if both are true.
- "CNY 20 off" only applies if a, c, and d are all true and evaluated first.
- "Double points" applies when d is true and no higher-priority condition is met.
- "Free shipping" applies only if f is true and no higher-priority condition is met.
- Current observations and environment feedback always override this skill.