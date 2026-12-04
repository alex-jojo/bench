# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority (P0-P3) based on service status, deadlines, sender role, and urgency requests using a hierarchical condition evaluation framework.

## Possible Strategies
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Deadline (d) + executive sender (e)
3. Check for P2: Executive sender (e) + urgent request (f)
4. Default to P3 if no conditions are met

## Retrieved Lessons
- From mx-email-priority-framework: Sequential evaluation of conditions (P0 > P1 > P2 > P3) ensures consistent priority assignment.
- From MX-mx12-h06: When a service failure occurs with no workaround but no business impact, P0 is not triggered.
- From MX-mx12-h20: A deadline combined with executive sender status triggers P1 even without business impact.

## Execution Checklist
1. **Verify service failure (a):** Check if the email explicitly states a service failure.
2. **Check business impact (b):** Confirm if customer operations are affected.
3. **Confirm no workaround (c):** Verify if the email states no workaround is available.
4. **If a, b, and c are all true:** Assign P0 immediately.
5. **Check for deadline (d):** Look for any stated deadline in the email.
6. **Verify executive sender (e):** Confirm if the sender is an executive.
7. **If d and e are true:** Assign P1.
8. **Check urgent request (f):** Determine if the sender explicitly requests urgent action.
9. **If e and f are true:** Assign P2.
10. **If none of the above conditions are met:** Assign default P3.

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3) to avoid misclassification.
- A deadline (d) alone does not trigger P1 unless paired with an executive sender (e).
- Urgency requests (f) only elevate priority to P2 when paired with an executive sender (e).
- Business impact (b) is not required for P1 if deadline (d) and executive sender (e) are both true.

Current observations and environment feedback always override this skill.