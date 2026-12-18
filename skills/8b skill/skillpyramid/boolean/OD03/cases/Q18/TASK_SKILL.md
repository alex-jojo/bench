# Promotion Evaluation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating conditions with OR logic, using a default fallback when all conditions fail.

## Possible Strategies
1. Evaluate the first condition: Check if (a OR b) is true. If true, apply "Double points".
2. If the first condition fails, evaluate the second condition: Check if (c OR d) is true. If true, apply "CNY 20 off".
3. If the second condition fails, evaluate the third condition: Check if (e OR f) is true. If true, apply "Free shipping".
4. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **OD-od03-h05**: The presence of `a` (first order) and `b` (membership) triggers "Double points" if evaluated first.
- **Promotion-Evaluation-Workflow**: Conditions are evaluated in sequence, with OR logic for each condition.
- **OD-od03-h18**: The default "No promotion" applies only if all conditions fail, which is not the case here.

## Execution Checklist
1. **Check Condition 1**: Is `a` (prior orders 0) or `b` (membership) true?  
   - In this case: `a` is true (prior orders 0), `b` is true (membership status is "Member").  
   - **Result**: Condition 1 is true → Apply **"Double points"**.

2. **Verify Feedback**: Confirm that "Double points" is the first true condition.  
   - Feedback rules out other labels, but "Double points" is valid here.  

## Cautions
- Conditions use OR logic, so any true fact in a condition triggers the promotion.  
- Feedback only eliminates submitted labels, not confirms the correct one.  
- Ensure conditions are evaluated in the specified order to avoid misapplication.  
- The default "No promotion" is only used if all conditions explicitly fail.  

Current observations and environment feedback always override this skill.