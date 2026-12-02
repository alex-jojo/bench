# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If no service failure or customer impact, check if no workaround is available (c). If true, assign P1.
4. If no service failure, customer impact, or workaround, check for deadline (d) or executive sender (e) or urgent request (f). If true, assign P0.
5. If none of the above, assign P3.

## Retrieved Lessons
- **Service failure (a)** takes precedence over other factors if true. (MX-mx03-h16)
- **Customer impact (b)** and **no workaround (c)** both map to P1. (MX-mx03-h04)
- **Executive sender (e)** and **urgent request (f)** can trigger P0 if other conditions are false. (MX-mx03-h01)
- **Service failure (a)** with customer impact (b) and no workaround (c) still triggers P0. (MX-mx03-h09)

## Execution Checklist
- **Check if service failure (a) is reported**: Yes (internal processing service failed).
- **Check if customer business is affected (b)**: Yes (customer work blocked).
- **Check if no workaround is available (c)**: Yes (no workaround available).
- **Check for deadline (d)**: No (no agreed delivery date).
- **Check if sender is executive (e)**: Yes (COO).
- **Check for urgent request (f)**: Yes (explicit urgent request).

**Decision**: The first true condition is **a (service failure)**, which triggers **P0**. Other factors (b, c, e, f) are secondary but do not override the priority set by the first true condition.

## Cautions
- Always evaluate conditions in order (a → b → c → d → e → f).
- Service failure (a) is the highest priority if true, even if other factors like customer impact (b) or urgent request (f) are present.
- If a service failure is reported but the customer is unaffected (b = false), the priority depends on other conditions (e.g., executive role or urgent request).
- Ensure the email's content is fully parsed to avoid missing key facts (e.g., deadlines, workarounds).