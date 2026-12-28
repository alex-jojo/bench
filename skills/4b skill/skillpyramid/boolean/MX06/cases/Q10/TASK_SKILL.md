# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assess the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, evaluate (b AND c) OR d (customer impact and no workaround, or deadline). If true, assign P1.
3. If the first two conditions are false, check if the sender is an executive (e) or requests urgent action (f). If true, assign P0.
4. If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) → P0. Executive (e) or urgent request (f) → P0.
- **MX-mx06-h04**: Deadline (d) and urgent request (f) → P0.
- **MX-mx06-h10**: Urgent request (f) and deadline (d) → P0.

## Execution Checklist
- **Check a (service failure)**: Is the email reporting a service failure? If yes → P0.
- **Check (b AND c) OR d**: Is the customer affected (b) and no workaround available (c), or is there a deadline (d)? If yes → P1.
- **Check e OR f**: Is the sender an executive (e) or does the email request urgent action (f)? If yes → P0.
- **Default**: If none of the above, assign P3.

## Cautions
- Always evaluate conditions in strict order: a → (b AND c) OR d → e OR f.
- Ensure the sender's role (e) and explicit urgent request (f) are checked when applicable.
- The presence of multiple true conditions (e.g., e and f) does not override the first true condition in the ordered checks.
- Current observations and environment feedback always override this skill.