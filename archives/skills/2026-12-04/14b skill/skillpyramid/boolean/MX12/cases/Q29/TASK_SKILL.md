# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using hierarchical condition evaluation based on service status, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: P0 (service failure + business impact + no workaround) > P1 (deadline + executive sender) > P2 (executive sender + urgent request) > P3 (default). Use mx-email-priority-framework's sequential checks.

## Retrieved Lessons
- From mx-email-priority-framework: P0 requires a+b+c (service failure, business impact, no workaround). P1 requires d+e (deadline + executive). P2 requires e+f (executive + urgent request). Default to P3 if none apply.
- From MX-mx12-h06: If a+b+c are true, assign P0 immediately regardless of other conditions. If none apply, default to P3.
- From MX-mx12-h05: Urgent requests (f) only elevate priority if paired with executive sender (e). Deadlines (d) alone do not trigger urgency.

## Execution Checklist
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if deadline (d) is stated AND sender is executive (e) → assign P1
3. If not, check if sender is executive (e) AND urgent request (f) → assign P2
4. If none apply, default to P3

## Cautions
- Strictly follow evaluation order: P0 > P1 > P2 > P3
- Deadlines (d) alone do not trigger P1 unless paired with executive sender (e)
- Urgent requests (f) only elevate priority when paired with executive sender (e)
- Workaround availability (¬c) reduces urgency even with business impact (b)
- Default to P3 if all conditions fail, even if urgency requests (f) exist without executive status (e)

Current observations and environment feedback always override this skill.