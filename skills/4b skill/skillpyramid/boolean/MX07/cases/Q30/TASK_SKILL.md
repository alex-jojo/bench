# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, business impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate conditions in order: (a) service failure, (b) business impact, (c) no workaround, (d) deadline, (e) executive sender, (f) urgent request. First true condition determines priority; default is P3 if none apply.

## Retrieved Lessons
- **MX-mx07-h05**: If the customer's business is affected (b), assign P1.
- **MX-mx07-h08**: If a deadline (d) or executive sender (e) is true, assign P0.
- **MX-mx07-h11**: If service failure (a) is true, assign P0. If deadline (d) and executive sender (e) are true, assign P2.
- **MX-mx07-h04**: If no workaround (c) is true, assign P2.
- **MX-mx07-h10**: If business impact (b) is true, assign P1.

## Execution Checklist
1. **Check service failure (a)**: If true, assign **P0**.
2. If (a) is false, **check business impact (b)**: If true, assign **P1**.
3. If (b) is false, **check no workaround (c)**: If true, assign **P2**.
4. If (c) is false, **check deadline (d)**: If true, assign **P0**.
5. If (d) is false, **check executive sender (e)**: If true, assign **P0**.
6. If (e) is false, **check urgent request (f)**: If true, assign **P0**.
7. If none of the above, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order: a → b → c → d → e → f.
- Deadline (d) and executive sender (e) override other conditions if true.
- Urgent request (f) overrides all other conditions if true.
- The default (P3) is only used if none of the conditions are true.
- Current observations and environment feedback always override this skill.