# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. **Check service failure (a):** If the email reports a service failure, assign P0.
2. **Else check deadline (d):** If a deadline is explicitly stated, assign P0.
3. **Else check no workaround (c):** If no workaround is available, assign P2.
4. **Else check customer impact (b):** If the customer's business is affected, assign P1.
5. **Else check executive sender (e) or urgent request (f):** If the sender is an executive or an urgent request is explicitly made, assign P0 or P3.
6. **Default:** If none of the above conditions apply, assign P3.

## Retrieved Lessons
- **email-priority-determination:** Evaluates conditions in order (a → d → c → b → e/f) and assigns priority based on the first true condition.
- **MX-mx09-h06:** Delegates to the standardized conditional evaluation framework for priority determination.
- **MX-mx09-h07:** Focuses on service failure, customer impact, and no workaround conditions with a default priority of P3.
- **MX-mx09-h09:** Uses a structured framework for service failure, customer impact, and urgent requests.

## Execution Checklist
- **Check service failure (a):** The email reports a service failure (true/false).
- **Check deadline (d):** The email states a deadline (true/false).
- **Check no workaround (c):** No workaround is available (true/false).
- **Check customer impact (b):** The customer's business is affected (true/false).
- **Check executive sender (e):** The sender is an executive (true/false).
- **Check urgent request (f):** The sender explicitly asks for urgent or immediate action (true/false).

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- The default (P3) is used only if none of the conditions are true.
- Always verify the first true condition in the sequence (a → d → c → b → e/f).
- The priority must align with the first applicable condition.