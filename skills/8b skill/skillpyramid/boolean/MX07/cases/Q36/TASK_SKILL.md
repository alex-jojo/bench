# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) based on organizational policies and email content analysis.

## Possible Strategies
1. Check for explicit urgent request indicators (f) first
2. If none found, evaluate deadline/business impact (d AND b)
3. If neither, check executive involvement/service failure/workaround (e OR a OR c)
4. Default to P3 if none apply

## Retrieved Lessons
- Use detect-explicit-urgent-request to identify urgent request indicators
- Prioritize explicit urgent requests (f) over other conditions
- Evaluate deadlines (d) and business impact (b) together
- Consider service failures (a), executive involvement (e), or no workaround (c) as secondary conditions

## Execution Checklist
1. Check if sender explicitly asks for urgent/immediate action (f):
   - Look for keywords like "urgent", "immediately", "act now"
   - In this email: "This is urgent. Please act immediately..." → f = true
2. If f = true, assign P0 immediately
3. If f = false, check if deadline (d) AND business impact (b):
   - Deadline: "delivery must be completed by 09:00 on November 10" → d = true
   - Business impact: "customer has confirmed that their work is blocked" → b = true
   - Both conditions met → assign P1
4. If neither f nor (d AND b), check executive involvement (e), service failure (a), or no workaround (c):
   - Sender is Project Specialist (e = false)
   - Service is running normally (a = false)
   - No workaround available (c = true)
   - Assign P2 for no workaround
5. If none apply, default to P3

## Cautions
- Explicit urgent request (f) always overrides other conditions
- Deadline (d) and business impact (b) must both be true for P1
- Service failure (a) takes precedence over no workaround (c) if both are true
- Executive involvement (e) is a separate condition that can trigger P0

Current observations and environment feedback always override this skill.