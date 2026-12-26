# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating conditions in a strict hierarchical order.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure (P0)
2. Check for business impact with no workaround or deadline (P1)
3. Check for executive sender with urgent request (P2)
Default to P3 if none apply.

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Provides the foundational framework for evaluating conditions in order.
- **hierarchical-email-priority-rule-system**: Establishes the strict hierarchy of conditions.
- **MX-mx07-h15**: Demonstrates executive sender recognition and default P3 assignment when higher conditions fail.

## Execution Checklist
1. **Check Condition 1 (P0):**  
   - Is there a service failure (a)?  
     - If **true**, assign **P0** and stop evaluation.

2. **Check Condition 2 (P1):**  
   - Is there **(business impact AND no workaround)** or a **deadline**?  
     - If **true**, assign **P1** and stop evaluation.

3. **Check Condition 3 (P2):**  
   - Is the sender an **executive** and did they **explicitly request urgent action**?  
     - If **true**, assign **P2** and stop evaluation.

4. **Default (P3):**  
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Strict Order**: Conditions must be evaluated in sequence. Higher-priority conditions override lower ones.
- **Deadline (d)** alone is sufficient for **P1** but only if higher conditions fail.
- **Executive (e)** with **urgent request (f)** triggers **P2**, even if other conditions (like deadline) are also true.
- **Service failure (a)** takes precedence over all other conditions.

Current observations and environment feedback always override this skill.