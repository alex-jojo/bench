# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service status, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Deadline (d) or executive sender (e)
3. Check for P2: Urgent request (f)
4. Default to P3 if none apply

## Retrieved Lessons
- Hierarchical condition order from "email-priority-evaluation-hierarchy" ensures P0 conditions override lower priorities
- "MX-mx09-h02" clarifies deadlines (d) require P1 unless explicitly non-urgent (¬f)
- "MX-mx09-h13" confirms urgent requests (f) trigger P2 regardless of other factors

## Execution Checklist
1. Verify service status (a): Is there a service failure?
2. Check business impact (b): Is customer work affected?
3. Confirm workaround availability (c): Is there no workaround?
4. If a+b+c all true → Assign P0
5. Else check deadline (d): Is there a stated deadline?
6. Check sender role (e): Is sender an executive?
7. If d or e true → Assign P1
8. Check urgency request (f): Does sender ask for urgent action?
9. If f true → Assign P2
10. If none apply → Assign P3 (default)

## Cautions
- Evaluation stops at first true condition
- Urgent requests (f) only trigger P2 if higher conditions are false
- Deadlines (d) or executive senders (e) override lower conditions but not P0
- Requires precise fact matching (e.g., "executive" role verification)

Current observations and environment feedback always override this skill.