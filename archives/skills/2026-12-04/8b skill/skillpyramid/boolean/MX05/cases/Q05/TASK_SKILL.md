# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct priority (P0-P3) to an email based on organizational policies and the content of the email.

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign P0.
2. **Check for business impact and no workaround (b AND c)**: If the customer's business is affected and no workaround exists, assign P0.
3. **Check for deadline and executive sender (d AND e)**: If the email includes a deadline and the sender is an executive, assign P1.
4. **Default to P3**: If none of the above conditions are met, assign P3.

## Retrieved Lessons
- **MX-mx05-h01**: Emails from executives without service failure, deadlines, or urgent requests default to P2.
- **MX-mx05-h04**: Executive senders with deadlines and service failures may trigger P1.
- **MX-mx05-h06**: Emails without service failure, deadlines, or urgent requests default to P3.

## Execution Checklist
1. **Check if the email reports a service failure (a)**: 
   - If true, assign **P0**.
2. **If service failure is not reported (a = false)**:
   - **Check if the customer's business is affected (b) and no workaround exists (c)**:
     - If both are true, assign **P0**.
   - **If not (b AND c = false)**:
     - **Check if the email includes a deadline (d) and the sender is an executive (e)**:
       - If both are true, assign **P1**.
     - **If not (d AND e = false)**:
       - **Check if the sender explicitly asks for urgent action (f)**:
         - If true, assign **P2**.
       - **If none of the above**: Assign **P3**.

## Cautions
- **Prioritize conditions in order**: Service failure (a) > business impact/no workaround (b AND c) > deadline/executive (d AND e).
- **Avoid assumptions**: Do not assume urgency from executive roles without explicit deadlines or requests.
- **Use all six facts**: Ensure each of the six facts (a-f) is used exactly once across conditions.

Current observations and environment feedback always override this skill.