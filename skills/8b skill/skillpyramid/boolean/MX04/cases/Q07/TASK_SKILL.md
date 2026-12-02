# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role according to organizational policy.

## Possible Strategies
Evaluate the email against three priority conditions in order:
1. **P0**: Service failure (a), customer impact (b), and no workaround (c) all true
2. **P1**: Deadline (d) explicitly stated
3. **P2**: Executive sender (e) or urgent request (f)
Default to **P3** if none of the above conditions are met

## Retrieved Lessons
- **Condition 1 (P0)**: Requires simultaneous service failure (a), customer impact (b), and no workaround (c). 
- **Condition 2 (P1)**: Any stated deadline (d), regardless of proximity, triggers P1.
- **Condition 3 (P2)**: Executive sender (e) or explicit urgent request (f) warrants P2.
- **Default (P3)**: Applies when none of the above conditions are satisfied.

## Execution Checklist
1. **Check for P0 conditions**: 
   - Is there a service failure (a)? 
   - Is the customer's business affected (b)? 
   - Is there no workaround available (c)? 
   *If all three are true → P0*
2. **Check for P1 condition**: 
   - Is there an explicitly stated deadline (d)? 
   *If true → P1*
3. **Check for P2 conditions**: 
   - Is the sender an executive (e)? 
   - Is there an explicit urgent request (f)? 
   *If either is true → P2*
4. **Default to P3** if none of the above conditions are met

## Cautions
- Conditions are evaluated in strict priority order (P0 > P1 > P2 > P3)
- Avoid assuming deadlines override service failures unless explicitly stated in policy
- Executive sender (e) and urgent request (f) are separate conditions that both trigger P2
- Always verify the presence of all required facts for each condition before classification

Current observations and environment feedback always override this skill.