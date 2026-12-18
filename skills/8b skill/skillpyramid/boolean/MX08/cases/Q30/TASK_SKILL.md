# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender urgency using ordered conditions.

## Possible Strategies
1. Check if **service failure (a)** and **customer impact (b)** are both true, or **no workaround (c)** is available (Condition 1).
2. If Condition 1 is false, check for **deadline (d)** (Condition 2).
3. If Conditions 1 and 2 are false, check if **sender is executive (e)** or **urgent request (f)** is explicitly stated (Condition 3).
4. Default to **P3** if all conditions are false.

## Retrieved Lessons
- **Condition 1** takes precedence: If service failure (a) and customer impact (b) are both true, or no workaround (c) exists, assign **P0** regardless of other factors.
- **Condition 2** (deadline) triggers **P1** if Condition 1 is false.
- **Condition 3** (executive sender or urgent request) triggers **P2** if Conditions 1 and 2 are false.
- **P3** is the default when none of the conditions apply.

## Execution Checklist
1. **Check Condition 1**:  
   - Is there a service failure (a)? ✅ Yes ("internal processing service has failed")  
   - Is customer business affected (b)? ✅ Yes ("customer's work is blocked")  
   - Is no workaround available (c)? ✅ Yes ("no workaround available")  
   → **Condition 1 is true** → Assign **P0**  

2. **Verify Overrides**:  
   - Deadline (d) is present but irrelevant if Condition 1 is true.  
   - Urgent request (f) is present but irrelevant if Condition 1 is true.  
   - Sender is executive (e) but irrelevant if Condition 1 is true.  

3. **Final Decision**:  
   - **Priority**: **P0** (Service failure + customer impact triggers highest priority)  

## Cautions
- **Condition order is critical**: Service failure + customer impact (a AND b) or no workaround (c) always override deadlines (d) and urgent requests (f).  
- **Avoid assumptions**: Confirm all facts (a-f) explicitly in the email before evaluation.  
- **Default to P3 only**: If none of the conditions are met, but Condition 1 is met here, P0 is required.  

Current observations and environment feedback always override this skill.