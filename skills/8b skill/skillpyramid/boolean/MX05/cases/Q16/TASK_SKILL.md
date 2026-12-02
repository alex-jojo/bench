# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails using a hierarchical condition evaluation schema that prioritizes service failure/business impact over deadlines/executives, and urgent requests over all other conditions.

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign P0.
2. **Check for business impact with no workaround (b AND c)**: If the customer's business is affected and no workaround exists, assign P1.
3. **Check for deadline, executive sender, or urgent request (d OR e OR f)**: If any of these conditions are met, assign P2.
4. **Default to P3**: If none of the above conditions are met, assign P3.

## Retrieved Lessons
- **MX-mx05-h04**: Executive involvement and deadlines elevate priority, but urgent requests (f) also trigger P2.
- **MX-mx05-h06**: Deadlines without urgency default to lower priority, but urgent requests override this.
- **email-priority-determination-framework**: Prioritize service failure/business impact (P0) over deadlines/executives (P1), and urgent requests (P2) over all.

## Execution Checklist
- **Check condition a**: Is the email reporting a service failure? If yes, assign P0.
- **Check condition b AND c**: Is the customer's business affected and is there no workaround? If yes, assign P1.
- **Check condition d OR e OR f**: Is there a deadline, is the sender an executive, or is there an urgent request? If yes, assign P2.
- **Default**: If none of the above, assign P3.

## Cautions
- Ensure conditions are evaluated in order (a > b AND c > d OR e OR f).
- Avoid assuming deadlines or urgency without explicit mention.
- Urgent requests (f) override all other conditions if present.
- Workaround availability (c) does not override P0 if service failure (a) or business impact (b) is present.

Current observations and environment feedback always override this skill.