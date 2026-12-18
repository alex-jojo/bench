# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by analyzing service failures, business impact, deadlines, and urgent requests using a standardized condition-checking framework to assign P0-P3.

## Possible Strategies
1. Extract facts from the email content to identify service failure (a), business impact (b), workaround availability (c), deadlines (d), executive sender (e), and urgent requests (f).
2. Evaluate conditions in order: 
   - Condition 1: (a AND b) OR (d AND e) → P0
   - Condition 2: (c OR f) → P1
   - Condition 3: (e OR f) → P2
3. Default to P3 if all conditions are false.

## Retrieved Lessons
- Use the exact condition order and fact mapping defined in the shared evaluation logic.
- All six facts (a, b, c, d, e, f) must be evaluated exactly once across conditions.
- Conditions must be evaluated in the specified order without modification.

## Execution Checklist
- **Check service failure (a):** Confirm the email reports a service failure.  
- **Check business impact (b):** Verify if the customer's business is affected.  
- **Check workaround availability (c):** Determine if no workaround is available.  
- **Check deadlines (d):** Identify if a deadline is explicitly stated.  
- **Check executive sender (e):** Confirm if the sender is an executive.  
- **Check urgent requests (f):** Identify if urgent or immediate action is explicitly requested.  
- **Apply condition logic:** 
  - If (a AND b) OR (d AND e) is true → Assign **P0**.
  - Else if (c OR f) is true → Assign **P1**.
  - Else if (e OR f) is true → Assign **P2**.
  - Else → Assign **P3** as default.

## Cautions
- Strictly follow the ordered condition evaluation. Do not skip or reorder conditions.
- Ensure all six facts (a-f) are accounted for in condition logic. Missing facts may lead to incorrect prioritization.
- Avoid assumptions about missing facts; strictly use only the information provided in the email.

Current observations and environment feedback always override this skill.