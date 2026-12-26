# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.

## Possible Strategies
Evaluate conditions in strict hierarchical order:
1. **P0**: Service failure (a) AND business impact (b) AND no workaround (c)
2. **P1**: Deadline (d) OR (business impact (b) AND no workaround (c)) OR (executive sender (e) OR urgent request (f))
3. **P2**: Executive sender (e) OR urgent request (f) OR deadline (d)
4. **P3**: Default if none of the above conditions are met

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms condition hierarchy: P0 > P1 > P2 > P3. A stated deadline (d) always counts, even if distant.
- **MX-mx11-h11**: Clarifies that a deadline (d) in the email triggers P1 if no higher priority condition is met.
- **MX-mx11-h02**: Emphasizes that P0 requires all three: service failure (a), business impact (b), and no workaround (c). A single fact (e.g., c alone) does not justify P0.
- **MX-mx11-h08**: Highlights that executive sender (e) and urgent request (f) together can justify P2, but only if higher conditions (P0/P1) are not met.

## Execution Checklist
1. **Parse email content** for:
   - **a**: Service failure (explicitly confirmed or implied)
   - **b**: Customer business affected (blocked, delayed, etc.)
   - **c**: No workaround available
   - **d**: Deadline stated (any time, regardless of proximity)
   - **e**: Sender is an executive (role explicitly mentioned)
   - **f**: Urgent/immediate action requested (e.g., "act immediately")

2. **Evaluate conditions in order**:
   - **Check P0**: If **a**, **b**, and **c** are all true → Assign **P0**
   - **Check P1**: If **d** is true, or **b** and **c** are true, or **e** or **f** is true → Assign **P1**
   - **Check P2**: If **e** or **f** or **d** is true (but higher conditions failed) → Assign **P2**
   - **Default to P3** if none of the above apply

3. **Apply constraints**:
   - **Order matters**: P0 must be checked before P1, and P1 before P2.
   - **Deadline (d)** is always valid, regardless of proximity.
   - **Urgent request (f)** is negated if the sender requests "usual schedule" instead.

## Cautions
- **Avoid assuming** that a single fact (e.g., no workaround or deadline) justifies P0 or P1. All conditions must be explicitly met.
- **Deadline (d)** must be explicitly stated in the email (e.g., "must be completed by 09:00") to count.
- **Urgent request (f)** is only valid if the sender explicitly asks for "urgent" or "immediate" action. A request to "follow the usual schedule" negates f.
- **Feedback overrides**: If feedback indicates a label was incorrect, re-evaluate the conditions without assuming the original interpretation was correct.

Current observations and environment feedback always override this skill.