# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition. 

## Possible Strategies
1. Check for service failure (a): If true, assign P0.
2. Else check deadline (d): If true, assign P0.
3. Else check no workaround (c): If true, assign P2.
4. Else check customer impact (b): If true, assign P1.
5. Else check executive sender (e) or urgent request (f): If true, assign P0 or P3.
6. Default: Assign P3 if none of the above conditions are true.

## Retrieved Lessons
- **email-priority-determination**: Structured evaluation of conditions in order (a → d → c → b → e/f).
- **MX-mx09-h06**: Delegation to shared conditional framework for priority classification.
- **MX-mx09-h07**: Focus on service failure, no workaround, and customer impact conditions.
- **MX-mx09-h09**: Structured framework for service failure, customer impact, and urgent requests.

## Execution Checklist
- **Check service failure (a)**: The email states the internal processing service is running normally → **false**.
- **Check deadline (d)**: No delivery date or deadline is agreed → **false**.
- **Check no workaround (c)**: "There is currently no workaround available for this request" → **true** → Assign **P2**.
- **Check customer impact (b)**: Customer's work is blocked → **true**, but overridden by c.
- **Check executive sender (e) or urgent request (f)**: Sender is a Project Specialist (not executive), but "This is urgent" → **true**, but overridden by c.

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.