# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and urgent requests, following a structured evaluation of conditions.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), and c (no workaround) in order. The first true condition determines the priority. If none are true, default to P3. Additional factors like deadlines (d) and executive status (e) are considered but do not override the primary conditions.

## Retrieved Lessons
- **MX-mx10-h14**: If a service failure (a) and no workaround (c) are true, prioritize **P0**.
- **MX-mx10-h04**: A service failure (a) alone determines **P0**.
- **MX-mx10-h10**: Service failure (a) and urgent request (f) together confirm **P0**.

## Execution Checklist
1. **Check for service failure (a)**: 
   - The email reports a service failure (e.g., "internal processing service has failed").
   - If true, assign **P0**.
2. **Check for customer impact (b)**: 
   - The customer's business is affected (e.g., "customer has confirmed their work is blocked").
   - If true, but a is already true, **P0** remains.
3. **Check for no workaround (c)**: 
   - No workaround is available (e.g., "There is currently no workaround available for this request").
   - If true, but a is already true, **P0** remains.
4. **Check for urgent request (f)**: 
   - The sender explicitly asks for immediate action (e.g., "This is urgent. Please act immediately").
   - If true, but a is already true, **P0** remains.
5. **Default to P3**: 
   - If none of a, b, c are true, assign **P3**.

## Cautions
- **Condition Order**: Always evaluate a (service failure) first, then b (customer impact), then c (no workaround). 
- **Executive Status (e)**: While an executive sender (e) may imply urgency, it does not override the primary conditions (a, b, c).
- **Deadline (d)**: A stated deadline (d) is a secondary factor and does not override the primary conditions.
- **Ambiguities**: If the email is unclear on key facts (e.g., whether a service failure is confirmed), further clarification may be needed.

Current observations and environment feedback always override this skill.