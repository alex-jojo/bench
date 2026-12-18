---
name: mx-mx06-h13
description: |
  Assign priority based on service failure, customer impact with no workaround, or executive urgency.
---

# MX-mx06-h13 Priority Assignment

## Purpose
Determine email priority using specific conditions: service failure, customer impact with no workaround, or executive urgency.

## When to Use
- Emails with explicit service failure (a)
- Emails where customer business is blocked (b) and no workaround exists (c)
- Emails from executives (e) requesting urgent action (f)

## Inputs / Expected Context
- Email content indicating service failure (a)
- Email content showing customer business impact (b) and no workaround (c)
- Email sender as executive (e) with urgent request (f)

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: (a OR (b AND c)) | provides: P0 assignment]  
   If service failure (a) or (b AND c), assign **P0** via shared logic.  
2. If (f) is true: Sender explicitly requests urgent action, assign **P0**.  
3. If (d AND e) is true: Deadline exists (d) and sender is executive (e), assign **P0**.  
4. Default: If none of the above, assign **P3**.

## Verification
Confirm:  
- (a OR (b AND c)) triggers P0 via shared logic  
- (f) or (d AND e) overrides lower-priority conditions  
- No conflicting conditions exist

## Constraints / Guardrails
- (b AND c) always takes precedence over (f) or (d AND e)  
- (a) is handled by the shared skill  
- Do not assign P0 for implied service failures without explicit mention  

## Output
Priority **P0** for (a OR (b AND c)), (f), or (d AND e); **P3** otherwise.
