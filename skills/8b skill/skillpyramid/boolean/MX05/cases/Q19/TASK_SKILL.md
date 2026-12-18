# Email Priority Assessor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority (P0-P3) by systematically checking service failure, urgent requests, and executive senders as defined by organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If no service failure, check if the sender explicitly requests urgent action (f) or is an executive (e). If true, assign **P0**.
3. If neither applies, check if the customer's business is affected (b) or a deadline (d) exists. If true, assign **P1**.
4. If none of the above, default to **P3**.

## Retrieved Lessons
- **mx-priority-evaluator**: Service failure (a) triggers P0, overriding other conditions.
- **mx-mx05-h05**: Executive senders (e) and urgent requests (f) elevate priority to P0.
- **mx05-h13-priority-evaluation**: Urgent requests (f) take precedence over business impact (b).

## Execution Checklist
- **Check service failure (a)**: "internal processing service is running normally" → **false**.
- **Check urgent request (f) or executive sender (e)**: "This is urgent" and sender is "Chief Operating Officer" → **true**.
- **Assign priority**: Urgent request (f) and executive sender (e) trigger **P0**.

## Cautions
- Avoid assuming deadlines (d) or workaround availability (c) unless explicitly stated.
- Ensure urgent request (f) is distinct from standard deadlines. Do not infer urgency from vague phrases like "reply as soon as possible" without explicit wording.

Current observations and environment feedback always override this skill.