# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, and urgency factors in strict order.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If no service failure or customer impact, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check if sender is executive (e) or explicitly asks for urgent action (f). If true, apply shared logic from MX-mx08-h02. Otherwise, default to P3.

## Retrieved Lessons
- Service failure (a) takes precedence over other factors
- Executive sender (e) or explicit urgent request (f) overrides default when no conditions apply
- No workaround (c) is a secondary priority after customer impact (b)
- Deadline (d) is only relevant if explicitly stated

## Execution Checklist
1. Check if email reports service failure (a): 
   - "internal processing service has failed" → ✅ True
   - Assign **P0** and skip remaining checks

2. If no service failure:
   - Check if customer business is affected (b): 
     - "customer has confirmed their work is blocked" → ✅ True
     - Assign **P1**

3. If no service failure or customer impact:
   - Check if no workaround is available (c): 
     - "no workaround available" → ✅ True
     - Assign **P2**

4. If none of the above:
   - Check if sender is executive (e): 
     - "Chief Operating Officer" → ✅ True
   - Check if explicitly asks for urgent action (f): 
     - "Please follow up on the usual schedule" → ❌ False (requests usual schedule)
   - Apply shared logic from MX-mx08-h02: 
     - No explicit urgent request → Default to **P3**

## Cautions
- Always evaluate conditions in strict order (a → b → c)
- Executive status (e) only affects priority when no conditions (a-c) are met
- Explicit urgent request (f) requires direct wording like "urgent", "immediately", or "asap"
- Deadline (d) is only relevant if explicitly stated in the email
- Default priority (P3) applies only when no conditions (a-c) are met and no urgent request is made