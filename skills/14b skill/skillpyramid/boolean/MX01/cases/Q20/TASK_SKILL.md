# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a hierarchical evaluation of service failures, business impact, workaround availability, deadlines, sender roles, and urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact + deadline or no workaround)
3. Check for P2 (executive sender or urgent request)
4. Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: P0 requires all three conditions (a, b, c) to be true.
- **priority-evaluation-framework**: P1 is triggered by either (b AND c) or a deadline (d).
- **MX-mx01-h20**: Urgent requests (f) only override default priority if higher conditions fail.

## Execution Checklist
1. **Check P0 Condition**: Confirm if the email reports a service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **Check P1 Condition**: If P0 is false, check if either (b AND c) or a deadline (d) is present. If true, assign **P1**.
3. **Check P2 Condition**: If P1 is false, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order; higher priority conditions must be checked first.
- A workaround (¬c) can mitigate urgency but does not override deadlines (d) or executive requests (e).
- Executive sender (e) alone does not override urgency requests (f) unless combined with other factors.
- Urgent requests (f) only trigger P2 if higher conditions (P0 and P1) are false.

Current observations and environment feedback always override this skill.