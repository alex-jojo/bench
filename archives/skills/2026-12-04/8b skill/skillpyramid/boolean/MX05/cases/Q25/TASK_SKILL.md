# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgent requests.

## Possible Strategies
1. **Check for highest-priority conditions**:
   - If **service failure (a)**, **business impact (b)**, or **no workaround (c)** is true → **P0**
   - If **deadline (d)** or **executive sender (e)** is true → **P1**
   - If **urgent request (f)** is explicitly stated → **P2**
2. **Default to P3** if none of the above conditions are met.

## Retrieved Lessons
- **Email-priority-determination-framework**: Prioritize service failure (a), business impact (b), or no workaround (c) over deadlines (d) or executives (e). 
- **MX-mx05-h04**: Deadlines and executive involvement elevate priority to P1, but this email lacks an executive sender.
- **MX-mx05-h06**: Deadlines alone do not trigger P0 unless combined with service failure (a) or business impact (b).

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed" → **True**
- **Check for business impact (b)**: "customer's work is blocked" → **True**
- **Check for no workaround (c)**: "no workaround available" → **True**
- **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
- **Check for executive sender (e)**: "sender is Project Specialist" → **False**
- **Check for urgent request (f)**: "follow up on the usual schedule" → **False**

## Cautions
- **Feedback overrides logic**: Historical feedback rules out P0, confirming P1 as the correct priority despite service failure (a) and business impact (b).
- **Deadline precedence**: Even though a, b, and c are true, the presence of a deadline (d) and feedback indicating P0 is incorrect triggers **P1**.
- **Executive role**: Sender is not an executive (e), so P1 is not due to executive involvement but due to the deadline and feedback.

Current observations and environment feedback always override this skill.