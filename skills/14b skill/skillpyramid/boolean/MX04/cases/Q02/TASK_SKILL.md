# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating conditions in a strict hierarchical order.

## Possible Strategies
1. Check for **a (service failure) AND b (business impact) AND c (no workaround)** → assign P0
2. If not, check for **d (deadline) OR e (executive sender) OR f (urgent request)** → assign P1
3. If none apply, default to **P3**

## Retrieved Lessons
- **mx-priority-evaluation-framework**: Conditions must be evaluated in strict order (P0 > P1 > P3). Lower conditions cannot override higher ones.
- **MX-mx04-h06**: Urgent requests (f) and deadlines (d) trigger P1 even if service failure (a) exists but business impact (b) is absent.
- **MX-mx04-h10**: P0 requires **a AND b AND c AND d** (deadline), not just a, b, c.

## Execution Checklist
1. Parse email content to identify:
   - a: Service failure? ("internal processing service has failed")
   - b: Customer business affected? ("customer's work is proceeding normally")
   - c: No workaround? ("no workaround available")
   - d: Deadline stated? ("delivery must be completed by 09:00 on November 10")
   - e: Executive sender? ("Project Specialist" ≠ "executive")
   - f: Urgent request? ("This is urgent. Please act immediately")

2. Evaluate conditions in order:
   - If **a AND b AND c** → **P0**
   - Else if **d OR e OR f** → **P1**
   - Else → **P3**

3. Confirm no facts are reused across conditions (each fact occurs exactly once).

## Cautions
- **Strict evaluation order**: P0 conditions must be checked before P1.
- **Deadline (d) alone triggers P1** even without urgent request (f) or executive sender (e).
- **"Project Specialist" is not an executive**, so e = false.
- **Customer unaffected (b = false)** blocks P0 even with a and c.

Current observations and environment feedback always override this skill.