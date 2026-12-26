# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.

## Possible Strategies
Evaluate conditions in strict hierarchy:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → Assign **P0**
2. If not, check if deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) → Assign **P1**
3. If not, check if sender is executive (e), urgent request (f), or deadline (d) is present → Assign **P2**
4. If none apply, assign **P3**

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms strict hierarchical evaluation of conditions (a-f) is required, with P0 overriding all lower priorities.
- **MX-mx11-h11**: Demonstrates that service failure (a) + business impact (b) + no workaround (c) = P0, even if deadline (d) is absent.
- **MX-mx11-h14**: Shows urgency (f) + service failure (a) + business impact (b) = P0 regardless of workaround availability (c).

## Execution Checklist
1. **Identify facts from email**:
   - a = Service failure reported? (Yes: "internal processing service has failed")
   - b = Customer's work blocked? (Yes: "customer has confirmed that their work is blocked")
   - c = No workaround available? (Yes: "no workaround available for this request")
   - d = Deadline stated? (No: "We have not agreed on a delivery date...")
   - e = Sender is executive? (Yes: "Chief Operating Officer")
   - f = Urgent request? (Yes: "This is urgent. Please act immediately...")

2. **Apply condition hierarchy**:
   - Condition 1: a AND b AND c → **P0** (All true)
   - Condition 2: d OR (b AND c) OR (e OR f) → Not evaluated (Condition 1 already triggered)
   - Condition 3: e OR f OR d → Not evaluated
   - Default: Not used

## Cautions
- **Order matters**: Lower conditions (P0) must be checked before higher ones (P1/P2).
- **Deadline (d) ambiguity**: A stated deadline always counts, regardless of proximity.
- **Urgent request (f) exclusion**: A request to "follow the usual schedule" negates f.

Current observations and environment feedback always override this skill.