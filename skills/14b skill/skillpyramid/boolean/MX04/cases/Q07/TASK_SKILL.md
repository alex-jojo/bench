# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Apply hierarchical evaluation of conditions in this order:
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Business impact (b) OR no workaround (c) OR deadline (d)
3. Check for P2: Executive sender (e) OR urgent request (f)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- From "hierarchical-email-priority-evaluation": Conditions must be evaluated in strict sequence with higher priorities overriding lower ones.
- From "email-priority-determination": P1 is triggered when business impact, no workaround, or deadline are present regardless of other factors.
- From "MX-mx04-h09": When service failure and business impact are present but a workaround exists, priority is P1.
- From "MX-mx04-h17": A deadline (d) alone does not justify higher priority without business impact (b) or urgent request (f).

## Execution Checklist
1. **Check for P0**: 
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all true → assign **P0**

2. **Check for P1**:
   - Confirm business impact (b) is true OR
   - Confirm no workaround (c) is true OR
   - Confirm deadline (d) is true
   - If any true → assign **P1**

3. **Check for P2**:
   - Confirm executive sender (e) is true OR
   - Confirm urgent request (f) is true
   - If any true → assign **P2**

4. **Default to P3**:
   - If none of the above conditions are met → assign **P3**

## Cautions
- Always evaluate conditions in strict hierarchical order (P0 > P1 > P2 > P3)
- Deadlines (d) alone do not justify higher priority without business impact (b) or urgent request (f)
- Executive sender (e) or urgent request (f) only trigger P2 if no higher conditions are met
- Default P3 only applies when **no conditions** (a-f) are met

Current observations and environment feedback always override this skill.