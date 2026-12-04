---
name: MX-mx03-h20
description: |
  Provisional Skill for Future Cases with Executive Urgency Check
---

# Provisional Skill for Future Cases with Executive Urgency Check

## Purpose
Determine priority for emails reporting service failures with deadlines or executive urgency.

## When to Use
When evaluating emails with service failures, deadlines, or executive urgency requests.

## Inputs / Expected Context
- a (service failure) status
- b (business affected) status
- c (no workaround) status
- d (deadline) status
- e (sender is executive) status
- f (urgent request) status

## Workflow
1. **Check for Executive Urgency:**  
   `[reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]`  
   - If sender is an executive (e) **and** explicitly requests urgent action (f), assign P0 immediately.

2. **Evaluate Service Failure with Deadline:**  
   - If a (service failure) **and** d (deadline) are true, assign P0.

3. **Check for Workaround Blockers:**  
   - If (a AND c) or (b AND c) or (c AND d) are true, assign P0.

4. **Fallback to Urgency Check:**  
   - If e OR f is true, assign P1 (but only if no higher conditions apply).

5. **Default Priority:**  
   - If none of the above conditions are met, assign P2 or P3 based on context.

## Verification
- Confirm e and f are both true for P0 via reuse reference.
- Validate a AND d for P0 if executive urgency is not triggered.
- Ensure P0 is not assigned unless conditions 1–3 are met.

## Constraints / Guardrails
- Executive urgency (e AND f) takes precedence over all other conditions.
- Do not assign P0 if c (no workaround) is false unless a or b is also true.
- Avoid defaulting to P1 unless all conditions are explicitly false.

## Output
Priority level (P0, P1, P2, or P3) based on evaluated conditions.
