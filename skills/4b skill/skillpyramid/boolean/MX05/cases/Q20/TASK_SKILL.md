# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the email's priority (P0, P1, P2, or P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) first. If either is true, prioritize based on their presence and urgency.
2. If no service failure or customer impact, evaluate deadlines (d) and urgent requests (f).
3. If no deadline or urgent request, check for workaround availability (c) and executive sender (e).

## Retrieved Lessons
- **Service failure (a)** and **customer impact (b)** are critical for P0. If both are true, prioritize P0.
- **No workaround (c)** is a key factor for P2 when service failure and customer impact are not present.
- **Deadline (d)** and **urgent request (f)** are evaluated next, with deadlines often overriding other factors.
- **Executive sender (e)** and **urgent request (f)** increase priority but are secondary to service failure and customer impact.

## Execution Checklist
1. **Check for service failure (a):** The email states the internal processing service has failed. ✅
2. **Check for customer impact (b):** The customer's work is blocked and cannot proceed. ✅
3. **Check for no workaround (c):** A workaround is available. ❌
4. **Check for deadline (d):** Delivery must be completed by 09:00 on November 10. ✅
5. **Check for executive sender (e):** Sender is a Project Specialist, not an executive. ❌
6. **Check for urgent request (f):** Sender explicitly requests immediate action. ✅

## Cautions
- **Service failure (a)** and **customer impact (b)** take precedence over deadlines (d) and urgent requests (f) if both are true.
- **No workaround (c)** is a critical factor for P2 when service failure and customer impact are not present.
- **Deadline (d)** and **urgent request (f)** are evaluated next, but their priority depends on the presence of service failure or customer impact.
- Always verify that the email's content aligns with the conditions and that all facts are correctly applied.