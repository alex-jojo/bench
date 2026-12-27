# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, business impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email's content against the three conditions in order: 
1. Service failure (a) → P0 or P2
2. (Customer impact (b) AND no workaround (c)) OR deadline (d) → P1 or P2
3. Executive sender (e) OR urgent request (f) → P0 or P1
Default to P3 if none apply.

## Retrieved Lessons
- **MX-mx03-h14**: No workaround (c) → P2 unless a deadline (d) is explicitly stated.
- **MX-mx03-h09**: Service failure (a) → P2 if customer is unaffected (b).
- **MX-mx03-h04**: No workaround (c) with no other conditions → P2.
- **MX-mx03-h19**: Deadline (d) with executive sender (e) → P0.
- **MX-mx03-h08**: Deadline (d) overrides service failure (a) in certain contexts.

## Execution Checklist
1. **Check for service failure (a)**: Is the service described as failing or blocked?  
   - This email states the service is running normally → **a = false**.
2. **Check for (b AND c) OR d**:  
   - **b (customer impact)**: Customer's work is blocked → **b = true**.  
   - **c (no workaround)**: No workaround available → **c = true**.  
   - **d (deadline)**: Delivery must be completed by 09:00 on November 10 → **d = true**.  
   - Since **(b AND c) = true**, this condition is **true**.
3. **Check for e OR f**:  
   - **e (executive sender)**: Sender is an executive → **e = true**.  
   - **f (urgent request)**: Sender asks to follow the usual schedule → **f = false**.  
   - **e OR f = true** (due to e).

## Cautions
- **Condition order matters**: Always evaluate a → (b AND c) OR d → e OR f in sequence.  
- **Deadline (d) overrides** if both (b AND c) and d are true, but only if the sender does not explicitly request urgency (f = false).  
- **Executive sender (e)** does not override deadlines (d) unless the deadline is explicitly stated.  
- **Feedback always overrides** the skill; adjust based on environment responses.