# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, deadline, executive sender, and urgency factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the email states a deadline (d). If true, assign P0.
3. If not, check if the sender is an executive (e). If true, assign P0.
4. If none of the above, use the default priority (P3).

## Retrieved Lessons
- **Deadline (d)**: An explicit deadline (e.g., "delivery must be completed by 09:00 on November 10") triggers **P0** (MX-mx02-h07).
- **Executive (e)**: While an executive sender (e) may imply urgency, **d** takes precedence in this framework (MX-mx02-h07).
- **Urgent request (f)**: A request to follow the usual schedule (e.g., "Please follow up on the usual schedule") makes **f** false, even if a deadline is near (MX-mx02-h07).

## Execution Checklist
- **Check for service failure (a)**: Is the email reporting a service failure?  
  → In this case, the service is confirmed to be running normally → **a = false**.
- **Check for deadline (d)**: Is there an explicit deadline?  
  → The email states "delivery must be completed by 09:00 on November 10" → **d = true**.
- **Check for executive sender (e)**: Is the sender an executive?  
  → The sender is the Chief Operating Officer → **e = true**.
- **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
  → The email requests to "follow up on the usual schedule" → **f = false**.

**Decision**: Since **d** (deadline) is true, the priority is **P0**.

## Cautions
- Deadlines (d) override other factors unless explicitly stated otherwise.
- Executive status (e) is only relevant if no deadline (d) is present.
- A request to follow the usual schedule (f) invalidates urgent action (f = false) even if a deadline is near.
- Always prioritize the first true condition in the order: a → d → e → default.