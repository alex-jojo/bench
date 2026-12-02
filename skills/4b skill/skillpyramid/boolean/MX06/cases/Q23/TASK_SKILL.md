# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email's priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), and f (urgent request) in order. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx06-h04**: A deadline (d) or urgent request (f) directly triggers P0.
- **MX-mx06-h12**: Service failure (a) is the highest priority (P0) when true.
- **MX-mx06-h15**: Customer impact (b) and no workaround (c) lead to P1.
- **MX-mx06-h20**: Service failure (a) with no customer impact (b) and no workaround (c) leads to P1.
- **MX-mx06-h18**: Executive involvement (e) and urgent request (f) override service failure (a) for P0.
- **MX-mx06-h06**: Service failure (a) with no customer impact (b) and no deadline (d) leads to P2.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (true).
   - **Action**: If true, priority is P0.
2. **Check for customer impact (b)**: The customer's work is blocked (true).
   - **Action**: If true, priority is P1 (but a takes precedence).
3. **Check for no workaround (c)**: No workaround is available (true).
   - **Action**: If true, priority is P2 (but a takes precedence).
4. **Check for deadline (d)**: Delivery must be completed by 09:00 on November 10 (true).
   - **Action**: If true, priority is P0 (but a takes precedence).
5. **Check for executive sender (e)**: Sender is a Project Specialist (false).
   - **Action**: No impact.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately." (true).
   - **Action**: If true, priority is P0 (but a takes precedence).

## Cautions
- **Order matters**: Evaluate conditions a → b → c → d → e → f strictly.
- **Service failure (a)** takes precedence over other conditions.
- **Deadline (d) and urgent request (f)** override a if present.
- **Customer impact (b)** and no workaround (c) are only relevant if a is false.
- **Executive (e)** and urgent request (f) are only relevant if a and d are false.