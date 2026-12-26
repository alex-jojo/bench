# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on predefined organizational criteria involving service status, business impact, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict hierarchical order:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0.
2. If deadline (d) or executive sender (e) is true → assign P1.
3. If urgent request (f) is true → assign P2.
4. Default to P3 if none apply.

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Service failure + business impact + no workaround (a+b+c) triggers P0. Deadlines (d) or executive senders (e) trigger P1. Urgent requests (f) trigger P2.
- **MX-mx09-h02**: Deadlines (d) with no urgent request (¬f) map to P1, even if business is affected (b) and no workaround (c) exists.
- **MX-mx09-h08**: When a deadline (d) is present but service failure (a) is false, P2 is correct if business is affected (b) and no workaround (c).

## Execution Checklist
1. **Check for P0**: Confirm if a (service failure), b (business impact), and c (no workaround) are all true.
   - In this case: a=true, b=true, c=false → P0 condition fails.
2. **Check for P1**: Confirm if d (deadline) or e (executive sender) is true.
   - In this case: d=true (deadline by 09:00 on 11/10), e=true (executive sender) → Assign P1.
3. **Check for P2**: Confirm if f (urgent request) is true.
   - In this case: f=false (sender says "follow the usual schedule") → Skip.
4. **Default to P3**: Only if all higher conditions fail.

## Cautions
- Evaluation stops at the first true condition. Do not skip conditions.
- Workaround availability (c) directly negates P0 eligibility.
- Executive sender (e) only triggers P1 if no higher conditions apply.
- Urgent request (f) only triggers P2 if higher conditions (a+b+c, d/e) are false.

Current observations and environment feedback always override this skill.