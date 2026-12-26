# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f). The first true condition determines priority; if all three (a, b, c) are false, use the default based on d, e, f.

## Possible Strategies
1. **Check for service failure (a):** If true, prioritize P0.
2. **Check customer impact (b):** If true, prioritize P1.
3. **Check no workaround (c):** If true, prioritize P2.
4. **If a, b, c are false, evaluate d, e, f:** 
   - Deadline (d) → P1
   - Executive sender (e) → P2
   - Urgent request (f) → P0

## Retrieved Lessons
- **MX-mx06-h12:** Service failure (a) overrides other conditions, but customer impact (b) and workaround (c) can lower urgency.
- **MX-mx06-h10:** Urgent request (f) overrides service failure (a) if deadline (d) is present.
- **MX-mx06-h06:** Executive sender (e) does not override service failure (a) if customer is unaffected (b) and no deadline (d) is mentioned.
- **MX-mx06-h15:** Customer impact (b) and no workaround (c) determine P1 if no urgent request (f) or deadline (d) is present.

## Execution Checklist
1. **Check condition a (service failure):** Is the email reporting a service failure?  
   - **False** (service is running normally).
2. **Check condition b (customer impact):** Is the customer's business affected?  
   - **False** (customer work is unaffected).
3. **Check condition c (no workaround):** Is a workaround unavailable?  
   - **False** (workaround is available).
4. **Evaluate d (deadline):** Is a deadline stated?  
   - **False** (no deadline mentioned).
5. **Evaluate e (executive sender):** Is the sender an executive?  
   - **False** (sender is a Chief Operating Officer).
6. **Evaluate f (urgent request):** Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately...").

## Cautions
- Conditions must be evaluated in strict order: a → b → c → d → e → f.
- If a, b, c are false, prioritize based on d, e, f. Urgent requests (f) override other factors.
- The sender's role (e) is only relevant if a, b, c, and d are false.
- Always verify the email's content against the conditions, as environment feedback may override assumptions.