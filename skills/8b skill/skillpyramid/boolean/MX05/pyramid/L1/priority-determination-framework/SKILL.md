---
name: priority-determination-framework
description: |
  Abstract framework for determining email priority based on service failure, business impact, deadlines, executives, and urgent requests.
---

## Purpose
Assigns priority (P0-P3) to emails using a hierarchical condition evaluation schema.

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
   - If **(a OR b)** is true → **P0** (Service failure or business impact)  
   - If **(c OR d)** is true → **P1** (No workaround or deadline)  
   - If **(e OR f)** is true → **P2** (Executive sender or urgent request)  
2. **Default**:  
   - If none of the above → **P3** (No critical conditions met)  

## Verification
- Confirm **P0** when service failure (a) or business impact (b) is present  
- Confirm **P1** when no workaround (c) or deadline (d) is specified  
- Confirm **P2** when sender is an executive (e) or urgent request (f) is made  
- Confirm **P3** when no conditions are met  

## Constraints / Guardrails
- Conditions are evaluated in priority order (highest to lowest)  
- Deadline (d) alone does not trigger P0 unless combined with a or b  
- Urgent request (f) overrides all conditions if present  
- Workaround (c) does not override P0 if a or b is present  

## Output
- Assigned priority level (P0, P1, P2, or P3) based on condition evaluation
