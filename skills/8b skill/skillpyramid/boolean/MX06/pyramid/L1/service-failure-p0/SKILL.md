---
name: service-failure-p0
description: |
  Prioritize P0 when a service failure is explicitly reported, delegating to shared logic for service failure (a) and customer impact with no workaround (b AND c).
---

# Service Failure Priority (P0)

## Purpose
Assign **P0** priority when an email explicitly reports a service failure, delegating to shared logic for service failure (a) and customer impact with no workaround (b AND c).

## When to Use
- Emails that explicitly state a service failure (e.g., "system downtime," "service outage")
- Emails where a service failure is confirmed by the sender (e.g., "our service is down")

## Inputs / Expected Context
- Email content explicitly mentioning a service failure (a = true)
- Optional: Deadline (d), urgent request (f), executive sender (e), customer impact (b), or workaround availability (c)

## Workflow
1. **Check for service failure (a):**  
   [reuse skill: priority-assignment-service-failure | when: a = true | provides: P0 for service failure or (b AND c)]  
   If the email explicitly reports a service failure or meets (b AND c), assign **P0** immediately.  
2. **Secondary conditions (if a is false):**  
   - If no service failure is reported, evaluate:  
     - (b AND d) → P1 (customer impact + deadline)  
     - (c OR e) → P2 (no workaround or executive sender)  
     - Default: P3 (no critical factors)  

## Verification
Confirm the email explicitly states a service failure (e.g., "our service is down," "system failure") or meets (b AND c). Ensure **P0** is assigned via the shared logic even if other conditions (e.g., deadlines, urgency) are present.

## Constraints / Guardrails
- **Service failure (a) always overrides other conditions.**  
- Do not assign P0 if the service failure is implied (e.g., "issues may occur") but not explicitly stated.  
- Avoid using P0 for non-critical service degradation (e.g., "slight delay") unless explicitly confirmed.  

## Output
Priority **P0** for emails explicitly reporting a service failure or meeting (b AND c), with fallback to lower-priority conditions if a is false.
