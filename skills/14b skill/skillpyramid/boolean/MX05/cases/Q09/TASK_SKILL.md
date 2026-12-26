# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchy of condition checks based on six boolean facts.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. If not, check if (deadline (d) AND executive sender (e)) OR (deadline (d) AND urgent request (f)) → P1
3. If not, check if urgent request (f) is true → P2
4. Default to P3 if none apply

## Retrieved Lessons
- When an email contains a deadline (d) and is from an executive (e), but lacks an explicit urgent request (f), prioritize as P1 (MX-mx05-h04)
- The presence of a service failure (a), business impact (b), and no workaround (c) would trigger P0, but only if all three are true (Priority-Evaluation-By-Condition-Order)
- If the sender explicitly requests to follow the usual schedule (f = false), even with a deadline (d), the priority defaults to P3 unless other conditions apply (MX-mx05-h15)

## Execution Checklist
1. Identify the six boolean facts from the email:
   - a = service failure (internal processing service failed)
   - b = business impact (customer work blocked)
   - c = no workaround (workaround is available → false)
   - d = deadline stated (delivery by 09:00 on November 10)
   - e = executive sender (Chief Operating Officer)
   - f = urgent request (follow usual schedule → false)

2. Evaluate conditions in strict order:
   - Check if a ∧ b ∧ c → false (c is false)
   - Check if (d ∧ e) ∨ (d ∧ f) → true (d ∧ e is true)
   - If any condition is true, assign corresponding priority and stop evaluation

3. Select priority label from allowed values: P0, P1, P2, P3

## Cautions
- Must ensure each of the six facts (a-f) is used exactly once across conditions
- Avoid overlapping fact usage in conditions
- Respect sender's explicit urgency requests even if deadline is distant
- The presence of a deadline (d) alone is not sufficient for P1 unless combined with e or f

Current observations and environment feedback always override this skill.