---
name: email-priority-determination-framework
description: |
  Hierarchical condition evaluation for email priority (P0-P3) based on service failure, business impact, deadlines, executives, and urgent requests.
---

## Purpose
Assigns priority (P0-P3) to emails using a hierarchical condition evaluation schema that prioritizes service failure/business impact over deadlines/executives, and urgent requests over all other conditions.

## When to Use
- When evaluating email urgency according to organizational policies  
- When assessing service failures (a), business impact (b), deadlines (d), executives (e), or urgent requests (f)  

## Inputs / Expected Context
- Email content reporting service failure, business impact, or no workaround  
- Presence of a stated deadline (d)  
- Sender's role (executive, e)  
- Explicit urgent request (f)  

## Workflow
1. **Check for highest-priority conditions**:  
   - If **(a OR b OR c)** is true → **P0** (Service failure, business impact, or no workaround)  
   - If **(d OR e)** is true → **P1** (Deadline or executive sender)  
   - If **f** is true → **P2** (Explicit urgent request)  
2. **Default**:  
   - If none of the above → **P3** (No critical conditions met)  

## Verification
- Confirm **P0** when service failure (a), business impact (b), or no workaround (c) is present  
- Confirm **P1** when deadline (d) or executive sender (e) is present without higher-priority conditions  
- Confirm **P2** when urgent request (f) is explicitly stated and no higher-priority conditions are met  
- Confirm **P3** when no critical conditions are met  

## Constraints / Guardrails
- Conditions are evaluated in priority order (highest to lowest): **(a/b/c) > (d/e) > f**  
- Deadline (d) alone does not trigger P0 unless combined with a or b  
- Urgent request (f) overrides all conditions if present  
- Workaround (c) does not override P0 if a or b is present  
- Executive sender (e) does not override P0 if a or b is present  

## Output
- Assigned priority level (P0, P1, P2, or P3) based on condition evaluation
