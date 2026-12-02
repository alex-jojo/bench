# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority (P0-P3) using standardized condition evaluation logic based on service failure, customer impact, deadline, executive sender, and urgent request conditions.

## Possible Strategies
1. Check if the email reports a service failure (a) and customer impact (b), or if no workaround exists (c) → P0
2. If false, check for stated deadline (d) with executive sender (e), or explicit urgent request (f) → P1
3. If false, check for executive sender (e) or explicit urgent request (f) → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Condition-evaluation-logic: Conditions must be evaluated in strict order (a-f), with P0 > P1 > P2 > P3
- mx-mx06-h03: Explicit urgent requests (f) trigger P1 if no deadline (d) or executive sender (e) is present
- mx-mx06-h15: Priority mapping follows P0 > P1 > P2 > P3 with default P3 for unmet conditions

## Execution Checklist
- **Check Condition 1**: Is the email reporting a service failure (a) and customer impact (b), or no workaround (c)?  
  - If true → **Priority: P0**
- **Check Condition 2**: Is there a stated deadline (d) with an executive sender (e), or an explicit urgent request (f)?  
  - If true → **Priority: P1**
- **Check Condition 3**: Is the sender an executive (e) or requesting urgent action (f)?  
  - If true → **Priority: P2**
- **Default**: If all conditions are false → **Priority: P3**

## Cautions
- Conditions must be evaluated in exact order (a-f)
- Explicit urgent requests (f) alone trigger P1 if no deadline (d) or executive sender (e)
- Default to P3 only if all conditions are unmet
- Verify deadlines (d) and workarounds (c) explicitly as their absence may influence priority

Current observations and environment feedback always override this skill.