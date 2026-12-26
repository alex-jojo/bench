# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency using a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## Possible Strategies
Evaluate conditions in strict sequence: 
1. **P0** if service failure (a) and business impact (b) are both true
2. **P1** if deadline (d) and urgent request (f) are both true
3. **P2** if executive sender (e) is true, or business impact (b) with no workaround (c), or deadline (d) with urgent request (f)
4. **P3** as default if none of the above apply

## Retrieved Lessons
- From `email-priority-hierarchical-evaluation-abstract`: Conditions must be evaluated in strict sequence, with earlier matches overriding later ones.
- From `MX-mx06-h07`: Executive sender (e) or urgent request (f) alone can trigger P2 even without deadline (d).
- From `MX-mx06-h18`: Service failure (a) and business impact (b) with a workaround (¬c) still trigger P1 if deadline (d) is present.
- From `MX-mx06-h04`: Feedback may rule out specific conditions, requiring careful validation of all six facts.

## Execution Checklist
1. **Identify facts**:
   - a: Service failure? (False in this case)
   - b: Customer's business affected? (True)
   - c: No workaround available? (False)
   - d: Deadline explicitly stated? (False)
   - e: Sender is an executive? (True)
   - f: Urgent action explicitly requested? (False)

2. **Evaluate conditions in order**:
   - Check if **a AND b** (P0 condition) is true → False
   - Check if **d AND f** (P1 condition) is true → False
   - Check if **e OR (b AND c) OR (d AND f)** (P2 condition) is true → e is true, so condition met

3. **Assign priority**:
   - First true condition is P2 (executive sender)

4. **Validate against default**:
   - If all conditions false, default to P3

## Cautions
- Must strictly follow the condition evaluation order (P0 > P1 > P2 > P3)
- Must not assume facts not explicitly stated in the email
- Executive sender (e) alone can trigger P2 even without deadline (d)
- A workaround (¬c) does not negate business impact (b) for P1 if deadline (d) is present
- Feedback may require re-evaluation if higher-priority conditions are unexpectedly ruled out

Current observations and environment feedback always override this skill.