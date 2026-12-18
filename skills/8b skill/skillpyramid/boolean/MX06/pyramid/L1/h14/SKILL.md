---
name: mx-mx06-h14
description: |
  Assign P0 priority when an email contains an explicit deadline (d), overriding other conditions. Delegates service failure logic to shared skill.
---

# Priority Assignment with Deadline Override

## Purpose
Assign **P0** priority when an email contains an explicit deadline (d), overriding other conditions. Delegates service failure logic to shared skill.

## When to Use
- Emails with explicitly stated deadlines (d)
- Emails where service failure (a) or customer impact with no workaround (b AND c) are present

## Inputs / Expected Context
- Email content with explicit deadline (e.g., "delivery must be completed by 09:00 on November 10")
- Email content indicating service failure (a) or customer impact with no workaround (b AND c)

## Workflow
1. **Check for deadline (d):** If the email explicitly states a deadline, assign **P0** immediately.  
2. **Check for service failure or customer impact with no workaround:**  
   [reuse skill: priority-assignment-service-failure | when: service failure (a) or customer impact with no workaround (b AND c) | provides: P0 assignment]  
   If true, assign **P0**.  
3. **Check for executive sender (e) and urgent action (f):** If the sender is an executive and requests urgent action, assign **P0**.  
4. **Default:** If none of the above, proceed to evaluate lower-priority conditions.

## Verification
Confirm the email explicitly states a deadline (e.g., "delivery must be completed by 09:00 on November 10") or contains service failure (a) or customer impact with no workaround (b AND c). Ensure deadline (d) overrides other conditions.

## Constraints / Guardrails
- **Deadline (d) always overrides other conditions.**  
- **Service failure (a) and customer impact with no workaround (b AND c) must be evaluated after deadline (d).**  
- Do not assign P0 if deadline (d) is not explicitly stated.  

## Output
Priority **P0** for emails with explicit deadlines (d), service failure (a), or customer impact with no workaround (b AND c).
