# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for explicit deadline (d) or urgent request (f) - prioritize P0
2. If not, check for executive sender (e) or business impact (b) - prioritize P1
3. If not, check for no workaround (c) - prioritize P2
4. Default to P3 if none apply

## Retrieved Lessons
- When a deadline (d) is explicitly stated, prioritize P0 regardless of other factors
- Executive sender (e) or business impact (b) trigger P1 only if prior conditions are false
- Workaround availability (c) determines P2 only when all prior conditions are false
- Urgent requests (f) override deadlines (d) and executive status (e) for P0

## Execution Checklist
- Check if email contains explicit deadline (d): "delivery must be completed by 09:00 on November 10"
- Verify if sender is executive (e): "Chief Operating Officer"
- Confirm if customer's business is affected (b): "customer has confirmed that their work is proceeding normally"
- Check for workaround availability (c): "workaround is available for this request"
- Check for explicit urgent request (f): "Please follow up on the usual schedule" (no urgent request)

## Cautions
- Prioritize P0 for any stated deadline (d) or explicit urgent request (f)
- Executive status (e) only matters if prior conditions are false
- Workaround availability (c) only affects priority if all prior conditions are false
- Always evaluate conditions in strict order: d/f → e/b → c → default

Current observations and environment feedback always override this skill.