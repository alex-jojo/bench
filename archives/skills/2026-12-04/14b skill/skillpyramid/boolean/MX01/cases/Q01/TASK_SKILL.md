# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service status, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check for executive sender (e) first - if true, assign P0 immediately
2. If urgency (f) is explicitly requested, assign P0 if paired with service failure, business impact, or deadline; otherwise assign P2
3. If service failure (a), business impact (b), and workaround exists (c) are all true, assign P0
4. If deadline (d) is stated and no higher conditions apply, assign P1
5. If workaround exists (c) and no higher conditions apply, assign P2
6. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- From Hierarchical-Email-Priority-Evaluation-Framework: Executive override (e) takes precedence over all other conditions
- From MX-mx01-h04: Deadline (d) alone is insufficient to justify P2 without urgency (f) or executive sender (e)
- From MX-mx01-h03: Combination of business impact (b), deadline (d), and urgency (f) consistently aligns with P0

## Execution Checklist
1. Parse email content for presence of:
   - Service failure (a)
   - Business impact (b)
   - Workaround availability (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)

2. Apply conditions in strict order:
   - If e is true → assign P0
   - If f is true → assign P0 if paired with a/b/d; else assign P2
   - If a + b + c are all true → assign P0
   - If d is true → assign P1
   - If c is true → assign P2
   - Default to P3

## Cautions
- Executive sender (e) condition takes precedence over all other factors
- Urgent request (f) must be explicitly stated (not implied by deadline)
- Workaround availability (c) may coexist with higher priority conditions but doesn't override them
- Deadline (d) alone is insufficient to justify P1 without higher conditions being false

Current observations and environment feedback always override this skill.