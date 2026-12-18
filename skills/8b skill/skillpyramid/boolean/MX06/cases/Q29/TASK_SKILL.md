# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and urgency signals per organizational policy.

## Possible Strategies
1. Check for explicit service failure (a) or customer impact with no workaround (b AND c) for P0
2. Evaluate deadlines (d) or executive sender/urgent request (e/f) for P1/P2
3. Default to P3 if no priority conditions are met

## Retrieved Lessons
- Service failure (a) always triggers P0, overriding other conditions
- Customer impact (b) with no workaround (c) combination triggers P0
- Executive sender (e) or urgent request (f) can trigger P0 if higher conditions are false
- Deadline (d) with urgent request (f) triggers P2
- P0 conditions must be explicitly stated; implied urgency is insufficient

## Execution Checklist
1. **Check for service failure (a):** 
   - Does the email explicitly state a service failure? 
   - (e.g., "system downtime," "service outage," "processing failure")

2. **Check for customer impact and no workaround (b AND c):** 
   - Is the customer's business affected? 
   - Is there no available workaround? 
   - (e.g., "business operations halted," "no alternative solution")

3. **Check for deadline (d):** 
   - Is there an explicit deadline mentioned? 
   - (e.g., "by Friday," "delivery date required")

4. **Check for executive sender (e) or urgent request (f):** 
   - Is the sender an executive? 
   - Does the email request urgent/immediate action? 
   - (e.g., "urgent," "immediate attention," "executive request")

5. **Default to P3:** 
   - If none of the above conditions are met, assign P3

## Cautions
- Always evaluate conditions in strict order (a > b/c > d > e/f > P3)
- Do not infer missing facts; rely only on explicit statements
- P0 overrides all other conditions when explicitly stated
- Avoid assigning P0 for implied urgency or non-critical service degradation

Current observations and environment feedback always override this skill.