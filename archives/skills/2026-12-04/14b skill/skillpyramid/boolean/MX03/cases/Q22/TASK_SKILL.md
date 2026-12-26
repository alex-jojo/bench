# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) according to organizational policy based on service status, business impact, workaround availability, and sender urgency.

## Possible Strategies
1. Check for executive-urgent condition (e AND f) first, which overrides all other conditions.
2. If no workaround is available (c) and service failure is not reported (a), check for business impact (b) and deadline (d) to determine P1.
3. Default to P2 if no higher priority conditions apply.

## Retrieved Lessons
- **executive-urgent-action-p0**: Executive+urgent request = P0 (not applicable here as f is false)
- **MX-mx03-h07**: When no workaround exists (c is true) and business impact (b) + deadline (d) are present, assign P1
- **MX-mx03-h04**: No workaround (c) triggers P0 only if combined with e+f (not applicable here)

## Execution Checklist
1. Confirm sender is an executive (e = true)
2. Check for explicit urgent request (f = false in this case)
3. Verify service status (a = false, no service failure)
4. Confirm business impact (b = true) and deadline (d = true)
5. Check workaround availability (c = true, no workaround)
6. Apply rule: When e is true but f is false, and c = true with b = true and d = true, assign P1

## Cautions
- Do not assume urgency from deadlines alone; explicit request (f) is required for P0
- Service status (a) must be explicitly confirmed (not assumed from other conditions)
- When c = true (no workaround), business impact (b) and deadline (d) must both be true to assign P1

Current observations and environment feedback always override this skill.