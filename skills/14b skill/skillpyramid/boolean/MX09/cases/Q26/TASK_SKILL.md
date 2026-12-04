# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency based on service status, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. Check if deadline (d) or executive sender (e) is true → P1
3. Check if urgent request (f) is true → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-hierarchy** establishes the condition hierarchy: (a+b+c) > (d/e) > f > default
- **MX-mx09-h13** clarifies urgent requests (f) trigger P2 even with deadlines (d) if business is unaffected (¬b)
- **MX-mx09-h08** emphasizes service status checks: P0 requires a+b+c, P2 can apply with d if a is false

## Execution Checklist
1. Confirm service status (a): "internal processing service is running normally" → a = false
2. Confirm business impact (b): "customer... unaffected" → b = false
3. Confirm workaround availability (c): "workaround is available" → c = false
4. Check for deadline (d): "no delivery date... agreed" → d = false
5. Check sender role (e): "Project Specialist" ≠ executive → e = false
6. Check urgent request (f): "This is urgent. Please act immediately" → f = true
7. Apply hierarchy: Since f is true and higher conditions are false, assign P2

## Cautions
- Always evaluate conditions in strict order, stopping at the first true condition
- Urgent requests (f) only trigger P2 if higher conditions (a+b+c, d/e) are false
- Deadlines (d) or executive senders (e) override lower conditions but not P0
- Explicit non-urgent instructions (¬f) can override a+b+c in some cases (see MX-mx09-h11)

Current observations and environment feedback always override this skill.