# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating three conditions: service failure with business impact and no workaround (P0), deadline or urgency request (P1/P2), and business impact with no workaround (P2). Default to P3 if no conditions apply.

## Possible Strategies
1. **Check Condition 1 (P0):** If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c), assign **P0** immediately.
2. **Check Condition 2 (P1/P2):** If a deadline (d) is stated or the sender explicitly requests urgency (f), evaluate:
   - If the sender is an executive (e) and a deadline is stated → assign **P1**.
   - If a deadline is stated without an executive sender or urgency request → assign **P1** if business impact (b) is present, **P2** otherwise.
3. **Check Condition 3 (P2):** If the customer's business is affected (b) and no workaround is available (c), assign **P2**.
4. **Default (P3):** If none of the above conditions apply, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluation-framework:** Hierarchical evaluation of service failures, business impact, deadlines, sender role, and urgency requests.
- **email-priority-evaluation-abstract-pattern:** Sequential evaluation of three conditions with sub-rules for deadlines, executive senders, and urgency requests.
- **MX-mx08-h20:** If a, b, and c are all true, assign **P0** immediately. Deadlines and sender roles only matter if the initial trio is false.

## Execution Checklist
1. **Verify Service Failure (a):** Check if the email mentions a service failure.  
   - *Example:* "internal processing service is running normally" → **a = false**.
2. **Assess Business Impact (b):** Determine if the customer's business is affected.  
   - *Example:* "customer's work is blocked" → **b = true**.
3. **Check Workaround Availability (c):** Confirm if a workaround is available.  
   - *Example:* "workaround is available" → **c = false**.
4. **Evaluate Deadline (d):** Identify if a deadline is stated.  
   - *Example:* "delivery must be completed by 09:00 on November 10" → **d = true**.
5. **Check Sender Role (e):** Determine if the sender is an executive.  
   - *Example:* "Project Specialist" → **e = false**.
6. **Assess Urgency Request (f):** Check if the sender explicitly requests urgency.  
   - *Example:* "follow the usual schedule" → **f = false**.

## Cautions
- **Condition Order:** Always evaluate conditions in sequence (a → b → c → d → e → f). Higher-priority conditions (e.g., P0) must be checked first.
- **Deadline Interpretation:** Any stated deadline (regardless of proximity) counts as **d = true**.
- **Sender Role Classification:** Executives (e.g., CTO, CEO) trigger higher priority, while non-executives (e.g., Project Specialist) do not.
- **Urgency Requests:** A request to follow the usual schedule (e.g., "acknowledge receipt") explicitly negates urgency (f = false).

Current observations and environment feedback always override this skill.