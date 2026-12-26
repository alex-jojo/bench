# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
Evaluate three ordered conditions composed of six distinct facts (a-f) in sequence:
1. Check if (a AND b AND c) → P0
2. Check if (a AND b) → P0 (if c is false)
3. Check if (d AND f) → P0
4. Check if (c AND d) → P1
5. Check if (e AND f) → P1
6. Check if (e AND f) → P2 (if no higher condition applies)
7. Check if (f) → P2
8. Check if (d) → P1
9. Check if (e) → P2
10. Default to P3 if all conditions fail

## Retrieved Lessons
- From mx-email-priority-evaluation-schema: A deadline (d) and urgent request (f) together trigger P0
- From MX-mx02-h11: Service failure (a), business impact (b), and no workaround (c) together trigger P0
- From MX-mx02-h04: A deadline (d) alone does not justify P1 unless paired with other urgent factors

## Execution Checklist
1. Identify if (a AND b AND c) is true → assign P0
2. If not, check if (a AND b) is true → assign P0
3. If not, check if (d AND f) is true → assign P0
4. If not, check if (c AND d) is true → assign P1
5. If not, check if (e AND f) is true → assign P1
6. If not, check if (e AND f) is true → assign P2
7. If not, check if (f) is true → assign P2
8. If not, check if (d) is true → assign P1
9. If not, check if (e) is true → assign P2
10. If all conditions fail → assign P3

## Cautions
- Must strictly follow condition evaluation order
- Default P3 only applies when all conditions are false
- Each fact a-f must be used exactly once across conditions
- A deadline (d) alone does not justify P1 unless paired with other urgent factors

Current observations and environment feedback always override this skill.