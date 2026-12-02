# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in order (a, b, c) to assign priority. If none apply, default to P3. Conditions check for service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency.

## Retrieved Lessons
- **Service failure (a):** If true, assign P0.
- **Business impact (b):** If true, assign P1.
- **No workaround (c):** If true, assign P2.
- **Deadline (d):** If true and not overridden, assign P0.
- **Executive sender (e):** If true, assign P0.
- **Explicit urgent request (f):** If true, assign P0.

## Execution Checklist
1. **Check if a (service failure) is true:** The email reports a service failure (true). Assign **P0**.
2. **If a is false, check b (business impact):** The customer's work is blocked (true), but since a is already true, this step is skipped.
3. **If b is false, check c (no workaround):** No workaround is available (true), but since a is true, this step is skipped.
4. **If none of a-c are true, check d (deadline):** A deadline is stated (true), but since a is true, this step is skipped.
5. **Check e (executive sender):** Sender is a Project Specialist (false).
6. **Check f (explicit urgent request):** Sender requests to follow the usual schedule (false).

## Cautions
- Conditions must be evaluated in strict order. Default (P3) applies only when none of a-c are true.
- Sender role (e) and explicit urgency (f) influence f and e conditions.
- The priority is determined by the first true condition in the ordered list (a → b → c). Deadlines (d) and executive status (e) take precedence over other conditions if they are true.
- The email's mention of a deadline may not independently justify P0 if a (service failure) is true.