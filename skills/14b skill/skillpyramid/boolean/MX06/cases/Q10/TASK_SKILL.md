# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by applying a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure (a) and business impact (b) are both true → P0
2. Check if deadline (d) and urgent request (f) are both true → P1
3. Check if executive sender (e) is true, or business impact (b) with no workaround (c), or deadline (d) with urgent request (f) → P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- From `email-priority-hierarchical-evaluation`: Conditions must be evaluated in strict order; earlier matches override later ones.
- From `MX-mx06-h07`: Executive sender (e) or urgent request (f) alone can trigger P2.
- From `MX-mx06-h18`: Business impact (b) with a workaround (¬c) does not trigger P0.
- From `MX-mx06-h10`: Urgent request (f) with a service failure (a) and deadline (d) triggers P0 even if business is not affected.

## Execution Checklist
1. Parse email content for:
   - Service failure (a) [False in this case]
   - Business impact (b) [True]
   - Workaround availability (c) [False]
   - Deadline (d) [False]
   - Executive sender (e) [True]
   - Urgent request (f) [True]

2. Evaluate conditions in order:
   - **Condition 1 (P0):** Check if (a AND b). If true, assign P0.
   - **Condition 2 (P1):** Check if (d AND f). If true, assign P1.
   - **Condition 3 (P2):** Check if (e) OR (b AND c) OR (d AND f). If true, assign P2.
   - **Default (P3):** If none of the above, assign P3.

3. Apply findings to this email:
   - a = False (service normal)
   - b = True (customer work blocked)
   - c = False (workaround exists)
   - d = False (no deadline)
   - e = True (executive sender)
   - f = True (urgent request)

   Condition 1: (False AND True) = False → Skip
   Condition 2: (False AND True) = False → Skip
   Condition 3: (True) → Assign P2

## Cautions
- Must strictly follow condition evaluation order; earlier conditions override later ones.
- Executive sender (e) and urgent request (f) combinations may trigger P2 but do not override P0/P1.
- Workaround availability (c) affects the evaluation of business impact (b) for P2.
- A deadline (d) must be explicitly stated to trigger P1.

Current observations and environment feedback always override this skill.