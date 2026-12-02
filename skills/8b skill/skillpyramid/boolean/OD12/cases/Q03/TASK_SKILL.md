# Promotion Eligibility Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions (membership, app placement, subtotal) in sequence. If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Possible Strategies
1. Check if membership status qualifies (b) using shared logic.
2. Verify app placement (c) if membership is not applicable.
3. Confirm subtotal meets threshold (d) if previous conditions fail.

## Retrieved Lessons
- **condition-evaluation-cny20off**: Prioritizes b > c > d for "CNY 20 off".
- **OD-od12-h08**: Uses a and b for "Double points".
- **OD-od12-h10**: Evaluates store-brand (e) and weekend (f) placements for alternative promotions.

## Execution Checklist
1. **Check Membership (b)**: Is the customer a "Member"?  
   - If **true**, apply "CNY 20 off" (via condition-evaluation-cny20off).  
   - If **false**, proceed to next condition.  

2. **Verify App Placement (c)**: Was the order placed through the app?  
   - If **true**, apply "CNY 20 off" (via condition-evaluation-cny20off).  
   - If **false**, proceed to next condition.  

3. **Confirm Subtotal (d)**: Is the subtotal ≥ CNY 200?  
   - If **true**, apply "CNY 20 off" (via condition-evaluation-cny20off).  
   - If **false**, default to "No promotion".  

4. **Check Store-Brand/Weekend (e/f)**: If all prior conditions fail, evaluate e and f for "Double points" or "Free shipping".  

## Cautions
- Conditions must be evaluated in strict order: **b > c > d**.  
- Store-brand (e) and weekend (f) logic only override if explicitly defined in task context.  
- Feedback rules out incorrect labels (e.g., "Free shipping" for condition c).  
- Always verify condition syntax matches task structure.  

Current observations and environment feedback always override this skill.