# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. P0: Service failure (a) + business impact (b) + no workaround (c)
2. P1: Business impact (b) + no workaround (c) OR deadline (d)
3. P2: Executive sender (e) OR urgent request (f)
4. Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Defines P0 as service failure + business impact + no workaround
- **priority-evaluation-framework**: Structures P1 as business impact + no workaround or deadline
- **MX-mx01-h20**: Notes urgent requests override default priority when no service failure or business impact is present

## Execution Checklist
1. **Check for P0**: Confirm if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **Check for P1**: If not, check if either (business impact + no workaround) or a deadline (d) is present. If true, assign **P1**.
3. **Check for P2**: If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **Default to P3**: If none of the above conditions apply, default to **P3**.

## Cautions
- Conditions must be evaluated in strict order; higher-priority conditions override lower ones.
- A workaround (¬c) can mitigate urgency but does not override deadlines (d) or executive requests (e).
- Executive sender (e) alone does not override urgency requests (f) unless combined with other factors.
- Urgent requests (f) only override default priority when no higher conditions (P0/P1) are met.

Current observations and environment feedback always override this skill.