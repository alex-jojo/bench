# Email Priority Evaluation via Hierarchical Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Check if sender is executive (e) → P0
2. Check if service failure (a) AND business impact (b) AND no workaround (c) → P0
3. Check if business impact (b) AND deadline (d) → P1
4. Check if deadline (d) OR urgent request (f) → P2
5. Default to P3 if all conditions false

## Retrieved Lessons
- From `email-priority-assignment-hierarchical-evaluation`: Conditions must be evaluated in strict sequence with priority levels strictly determined by the first true condition.
- From `MX-mx09-h04`: Urgent request (f = true) triggers P2 unless higher conditions are met.
- From `MX-mx09-h20`: Service failure (a), business impact (b), and no workaround (c) together trigger P0 regardless of other factors.

## Execution Checklist
1. **Check sender role** (e): Is the sender an executive? 
   - If yes → assign P0
2. **Check critical failure** (a AND b AND c): 
   - Service failure? 
   - Business impact? 
   - No workaround? 
   - If all true → assign P0
3. **Check impact + deadline** (b AND d): 
   - Business impact? 
   - Deadline stated? 
   - If both true → assign P1
4. **Check deadline/urgency** (d OR f): 
   - Deadline stated? 
   - Urgent request? 
   - If either true → assign P2
5. **Default** if all above false → assign P3

## Cautions
- Conditions must be evaluated in strict sequence (e → a+b+c → b+d → d/f)
- Default to P3 only when all conditions are false
- Priority levels are strictly determined by the first true condition in the evaluation sequence
- Sender role determination may require additional context beyond title
- Urgency requests (f) may override other factors but need confirmation against policy

Current observations and environment feedback always override this skill.