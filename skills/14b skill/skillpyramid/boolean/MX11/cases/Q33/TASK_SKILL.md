# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical condition evaluation system.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if deadline (d) exists with executive sender (e) or urgent request (f) → assign P1
3. If not, check if urgent request (f) is explicitly stated → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From "email-priority-evaluation-logic": Conditions must be evaluated in strict sequence, with earlier conditions overriding later ones
- From "MX-mx11-h06": Service failure + business impact + no workaround (a+b+c) always triggers P0 regardless of other factors
- From "MX-mx11-h11": Urgent requests (f) may not trigger higher priority if deadlines (d) are not imminent or sender is not executive (e)

## Execution Checklist
1. Identify if service failure (a), business impact (b), and no workaround (c) are all present in the email
   - If true → Assign P0 immediately
2. If not, check for:
   - Deadline (d) AND (executive sender (e) OR urgent request (f))
   - If true → Assign P1
3. If not, check for:
   - Urgent request (f) explicitly stated
   - If true → Assign P2
4. If none of the above apply → Assign P3 by default

## Cautions
- Strictly follow condition evaluation order - earlier conditions override later ones
- Verify executive status (e) and deadline immediacy (d) for P1 assignments
- A deadline (d) alone does not justify higher priority without additional factors
- Urgent requests (f) may not trigger P2 if conditions 1 or 2 are already met

Current observations and environment feedback always override this skill.