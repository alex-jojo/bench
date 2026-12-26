# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
Evaluate three ordered conditions: 
1. (Service failure AND business impact) OR no workaround → P0
2. (Deadline AND executive sender) OR urgent request → P1
3. Executive sender OR urgent request → P2
Default to P3 if all conditions fail

## Retrieved Lessons
- email-priority-evaluator: Prioritize based on service failure (a), business impact (b), deadline (d), executive sender (e), and urgent request (f) with strict condition ordering

## Execution Checklist
- Check if email reports service failure (a) and business impact (b) 
- Verify if (a AND b) OR no workaround (c) is true → Assign P0
- If Condition 1 fails, check if (deadline (d) AND executive sender (e)) OR urgent request (f) is true → Assign P1
- If Conditions 1-2 fail, check if executive sender (e) OR urgent request (f) is true → Assign P2
- If all conditions fail, assign P3 by default

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3)
- Deadline (d) and urgent request (f) are secondary unless higher-priority conditions are false
- Executive sender (e) only triggers P2 if earlier conditions are false
- "Follow usual schedule" explicitly negates urgent request (f)

Current observations and environment feedback always override this skill.