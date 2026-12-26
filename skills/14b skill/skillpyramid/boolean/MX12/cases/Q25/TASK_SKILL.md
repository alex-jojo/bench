# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on a strict hierarchical evaluation of service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if service failure (a), customer impact (b), and no workaround (c) all apply → P0
2. Check if deadline (d) and executive sender (e) apply → P1
3. Check if urgent action request (f) is present → P0
Default to P3 if none apply

## Retrieved Lessons
- From **email-priority-hierarchy-abstract-framework**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Lower-priority conditions cannot override higher-priority matches.
- From **email-priority-determination-via-condition-hierarchy**: (a AND b AND c) triggers P0. (d AND e) triggers P1. f alone triggers P0.
- From **MX-mx12-h14**: (d AND e) + (b AND c) without service failure (a) does not guarantee P0. Service failure (a) is critical for P0.

## Execution Checklist
1. **Check condition a (service failure)**:
   - If true, proceed to check b (customer impact) and c (no workaround).
   - If (a AND b AND c) is true → **P0**
2. **If condition a is false**:
   - Check condition d (deadline) and e (executive sender).
   - If (d AND e) is true → **P1**
3. **Check condition f (urgent action request)**:
   - If f is true → **P0**
4. **If none of the above apply** → **P3**

## Cautions
- **Service failure (a) is critical**: P0 requires a, b, and c to be true. Deadlines (d) or executive status (e) alone cannot trigger P0 without service failure.
- **Urgency requests (f)** override deadlines (d) but only if a is false.
- **"Usual schedule" requests** explicitly negate f (urgency request), even if deadlines are near.
- **Do not assume** that (d AND e) triggers P0. It maps to P1 unless overridden by higher conditions.

Current observations and environment feedback always override this skill.