# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, executive sender, or urgent request.

## Possible Strategies
1. Check if service failure (a) and customer impact (b) are both true. If yes, assign **P0**.
2. If not, check if sender is an executive (e) or explicitly requests urgent action (f). If either is true, assign **P2**.
3. If neither a and b nor e or f are true, check for a stated deadline (d). If true, assign **P1**.
4. If none of the above conditions are met, default to **P3**.

## Retrieved Lessons
- **mx-priority-check**: Executive urgency (e/f) triggers P2 when service failure (a) and customer impact (b) are false.
- **priority-assessment**: Deadline (d) is secondary to executive urgency (e/f) and overrides only when higher-priority conditions are absent.
- **mx-email-priority-check**: Service failure (a) and customer impact (b) together trigger P0, while executive sender (e) or urgent request (f) trigger P2.

## Execution Checklist
- **Check service failure (a)**: "internal processing service has failed" → **True**
- **Check customer impact (b)**: "customer has confirmed their work is proceeding normally" → **False**
- **Check executive sender (e)**: "sender is Chief Operating Officer" → **True**
- **Check urgent request (f)**: "Please follow up on the usual schedule" → **False**
- **Check deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**

## Cautions
- **Executive urgency (e) takes precedence over deadlines (d)** when both are true.
- **Service failure (a) and customer impact (b) must both be true** for P0.
- **Deadline (d) is only evaluated after** executive urgency (e/f) and service/customer impact (a/b).
- **Default to P3** only if no conditions (a, b, d, e, f) are met.

Current observations and environment feedback always override this skill.