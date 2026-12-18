# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, executive sender, urgent requests, and deadline conditions according to organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a) using the service-failure-p0-trigger skill
2. If no service failure, check if the sender is an executive (e)
3. If no executive sender, check for urgent request (f) or deadline (d)
4. If no urgent request or deadline, check if customer's business is affected (b)
5. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Service failure (a) takes precedence over all other conditions and triggers P0
- Executive sender (e) triggers P0 regardless of other factors
- Deadline (d) and urgent request (f) trigger P1 if no higher conditions
- Business impact (b) triggers P1 if no higher conditions
- "Follow usual schedule" negates urgent request (f)

## Execution Checklist
- Check if service failure (a) is reported: The email states "internal processing service is running normally" → **false**
- Check if sender is executive (e): Yue Lin is Chief Operating Officer → **true** (assign P0)
- Check for urgent request (f): "Please follow up on the usual schedule" → **false**
- Check for deadline (d): "delivery must be completed by 09:00 on November 10" → **true** (but overridden by executive status)
- Check if business is affected (b): "customer's work is proceeding normally" → **false**

## Cautions
- Executive sender (e) overrides all other conditions including deadlines (d)
- "Follow usual schedule" explicitly negates urgent request (f)
- Service failure (a) must be confirmed via the service-failure-p0-trigger skill before evaluating other conditions

Current observations and environment feedback always override this skill.