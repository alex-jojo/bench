# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If not, check if a deadline is stated (d). If true, assign P0.
5. If not, check if the sender is an executive (e). If true, assign P2.
6. If not, check if an urgent request is explicitly made (f). If true, assign P0.
7. If none apply, default to P3.

## Retrieved Lessons
- **priority-determination**: Use the condition-checking sequence (a → b → c → d → e → f) to assign priorities.
- **MX-mx07-h05**: Ensure all six factors are evaluated in order, with deadlines (d) and executive status (e) having priority over customer impact (b).
- **MX-mx07-h06**: Workaround availability (c) takes precedence over customer impact (b).

## Execution Checklist
- **Check a**: The email reports a service failure? **Yes** (internal processing service has failed).
- **Check b**: Is the customer's business affected? **No** (customer confirms work is unaffected).
- **Check c**: Is no workaround available? **No** (workaround is available).
- **Check d**: Is a deadline stated? **No** (no agreed delivery date or deadline).
- **Check e**: Is the sender an executive? **Yes** (Chief Operating Officer).
- **Check f**: Is there an urgent request? **No** (ask to follow usual schedule).

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Deadlines (d) and executive status (e) have priority over customer impact (b).
- Urgent requests (f) override all conditions except service failure (a).
- Workaround availability (c) takes precedence over customer impact (b).
- Current observations and environment feedback always override this skill.