# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating six factual conditions (a-f) in strict hierarchical order.

## Possible Strategies
1. Check for P0: Service failure (a) AND business impact (b)
2. Check for P1: Deadline (d) AND urgent request (f)
3. Check for P2: Executive sender (e) OR (business impact (b) AND no workaround (c)) OR (deadline (d) AND urgent request (f))
4. Default to P3 if none apply

## Retrieved Lessons
- From email-priority-hierarchical-evaluation: Conditions must be evaluated in strict sequence (P0 > P1 > P2 > P3). Earlier matches override later ones.
- From MX-mx06-h18: When a service failure blocks work (a ∧ b) but a workaround exists (¬c), deadline (d) triggers P1 over P2.
- From MX-mx06-h04: Urgent request (f) combined with business impact (b) and no workaround (c) may trigger P2 even without deadline (d).

## Execution Checklist
1. **Identify facts**:
   - a: Service failure? (False - "internal processing service is running normally")
   - b: Business impact? (True - "customer's work is blocked")
   - c: No workaround? (True - "no workaround available")
   - d: Deadline stated? (False - "no delivery date or completion deadline")
   - e: Executive sender? (False - "Project Specialist" role)
   - f: Urgent request? (True - "This is urgent. Please act immediately")

2. **Evaluate conditions in order**:
   - **P0**: Check (a ∧ b). False (a is false)
   - **P1**: Check (d ∧ f). False (d is false)
   - **P2**: Check (e ∨ (b ∧ c) ∨ (d ∧ f)). True (b ∧ c is true)

3. **Assign priority**:
   - First true condition is P2 → Assign P2

## Cautions
- Conditions must be evaluated strictly in sequence; do not skip earlier conditions.
- Sender role (e.g., "Project Specialist" vs. "Executive") impacts condition evaluation.
- "No workaround" (c) is critical for P2 when combined with business impact (b).
- Urgent request (f) without deadline (d) does not trigger P1.

Current observations and environment feedback always override this skill.