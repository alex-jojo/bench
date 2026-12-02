# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgency signals.

## Possible Strategies
1. Check for explicit deadline (d) or urgent request (f) - prioritize P0
2. Check for executive sender (e) or customer impact (b) - prioritize P1
3. Check for no workaround (c) - prioritize P2
4. Default to P3 if none apply

## Retrieved Lessons
- Emails with explicit urgent requests (f) or deadlines (d) trigger P0 regardless of other factors
- Executive senders (e) or customer impact (b) trigger P1 if higher conditions are false
- No workaround (c) triggers P2 when lower conditions are false
- The order of condition evaluation is critical: d/f → e/b → c

## Execution Checklist
- Check if email contains explicit deadline (d) or urgent request (f): 
  - If true → label as P0
- If not, check if sender is executive (e) or customer impacted (b): 
  - If true → label as P1
- If not, check if no workaround available (c): 
  - If true → label as P2
- If none apply, label as P3

## Cautions
- Always follow strict condition order: d/f > e/b > c
- Verify urgency explicitly stated (f) or near deadlines (d) before defaulting to lower priorities
- The absence of a deadline (d) or urgent request (f) does not automatically mean lower priority if other conditions apply
- Executive senders (e) have lower priority than explicit urgency (f) or deadlines (d)

Current observations and environment feedback always override this skill.