# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, executive involvement, and urgent requests.

## Possible Strategies
1. Check if **Condition 1** ((a AND b) OR c) is true → Assign **P0** (service failure, customer impact, or no workaround)
2. If not, check if **Condition 2** (d) is true → Assign **P1** (deadline)
3. If not, check if **Condition 3** (e OR f) is true → Assign **P2** (executive sender or urgent request)
4. Default to **P3** if all conditions are false

## Retrieved Lessons
- **Condition 1** ((a AND b) OR c) takes precedence over all other conditions. If true, assign **P0**.
- **Condition 2** (d) triggers **P1** if no higher-priority conditions are met.
- **Condition 3** (e OR f) triggers **P2** if lower-priority conditions are false.
- **Default**: **P3** if no conditions are met.

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a)? 
   - Is the customer's business affected (b)? 
   - Is there no workaround available (c)? 
   - If (a AND b) is true OR c is true → **P0**
2. **Check Condition 2**: 
   - Is there a stated deadline (d)? 
   - If true → **P1**
3. **Check Condition 3**: 
   - Is the sender an executive (e)? 
   - Is there an explicit urgent request (f)? 
   - If true → **P2**
4. **Default**: If all conditions are false → **P3**

## Cautions
- **Condition 1** overrides all other conditions. Even if a deadline (d) or urgent request (f) exists, **P0** takes precedence if (a AND b) OR c is true.
- **Condition 2** (deadline) only applies if Condition 1 is false.
- **Condition 3** (executive/urgent) only applies if Conditions 1 and 2 are false.
- Ensure all facts are explicitly stated in the email. Do not infer missing information.

Current observations and environment feedback always override this skill.