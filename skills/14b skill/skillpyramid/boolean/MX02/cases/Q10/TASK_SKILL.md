# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if service failure (a) and business impact (b) with no workaround (c) → P0
2. Check if deadline (d) and executive sender (e) → P0
3. Check if deadline (d) and urgent request (f) → P0
4. Check if executive sender (e) and urgent request (f) → P0
5. Check if service failure (a) and deadline (d) → P0
6. Check if service failure (a) and business impact (b) → P1
7. Check if urgent request (f) or no workaround (c) → P2
8. Check if deadline (d) or executive sender (e) → P1
9. Check if service failure (a) → P1
10. Check if business impact (b) → P1
11. Default to P3 if all conditions fail

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence, with P3 as the fallback when no conditions apply.
- From `MX-mx02-h10`: Executive urgency (e) and urgent request (f) together trigger P0 even if service is normal and workaround exists.
- From `MX-mx02-h13`: Service failure (a), business impact (b), and executive urgency (e AND f) can justify P1 even with a workaround available.
- From `MX-mx02-h20`: Urgent request (f) or no workaround (c) should trigger P2 unless higher conditions are met.

## Execution Checklist
1. Parse email content for presence of conditions a-f:
   - a: Service failure (internal processing not running)
   - b: Customer's business is affected (work blocked)
   - c: No workaround available
   - d: Deadline stated (explicit completion date)
   - e: Sender is an executive (role: COO, CTO, etc.)
   - f: Urgent/immediate action requested

2. Evaluate conditions in strict sequence:
   - If (a AND b AND c) → P0
   - Else if (d AND e) → P0
   - Else if (d AND f) → P0
   - Else if (e AND f) → P0
   - Else if (a AND d) → P0
   - Else if (a AND b) → P1
   - Else if (f OR c) → P2
   - Else if (d OR e) → P1
   - Else if (a) → P1
   - Else if (b) → P1
   - Else → P3

3. Use the first true condition in the sequence to assign priority.

## Cautions
- Conditions must be evaluated in strict order; earlier matches override later ones.
- Default to P3 only when all conditions are false.
- Do not assume deadline urgency (d) alone justifies higher priority without explicit urgency (f) or executive involvement (e).
- Verify sender role (e) explicitly from email metadata, not just content.

Current observations and environment feedback always override this skill.