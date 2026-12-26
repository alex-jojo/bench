# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0.
2. If not, check if deadline (d) or executive sender (e) is true → P1.
3. If not, check if urgent request (f) is true → P2.
4. Default to P3 if none apply.

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Hierarchical evaluation must strictly follow order: (a+b+c) > (d/e) > f > default.
- **MX-mx09-h08**: Deadlines (d) trigger P2 only when a is false. When a is true but b is false, d/e triggers P1.
- **MX-mx09-h02**: Deadlines (d) with no urgent request (¬f) → P1 even if business is affected (b) and no workaround (c) exist.
- **MX-mx09-h13**: Urgent requests (f) override business impact (b) when present.

## Execution Checklist
1. **Identify a**: Service failure reported? (Yes: "internal processing service has failed")
2. **Identify b**: Customer business affected? (No: "work is proceeding normally")
3. **Identify c**: No workaround available? (Yes: "no workaround available")
4. **Check if a AND b AND c**: (a=true, b=false, c=true) → Condition fails.
5. **Check d OR e**: Deadline (d: "delivery must be completed by 09:00 on November 10") and executive sender (e: "Chief Operating Officer") → Condition met → Assign **P1**.
6. **Verify f**: Urgent request? (No: "follow the usual schedule" explicitly negates f).
7. **Finalize**: No higher conditions apply. Deadline (d) and executive sender (e) trigger **P1**.

## Cautions
- Strictly follow condition order: P0 > P1 > P2 > P3.
- "Follow the usual schedule" explicitly negates f (urgent request) even with deadlines.
- Business impact (b) must be explicitly confirmed; "unaffected" means b is false.
- Executive sender (e) alone does not override P0 unless a+b+c are false.

Current observations and environment feedback always override this skill.