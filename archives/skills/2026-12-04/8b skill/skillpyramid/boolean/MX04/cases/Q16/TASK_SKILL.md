# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on urgency signals, deadlines, business impact, and service status.

## Possible Strategies
1. Check for explicit urgent request (f) first, as it directly triggers P0
2. If no urgent request, evaluate stated deadlines (d) for P2
3. If no deadline, check for business impact (b) and no workaround (c) for P0
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Urgent requests (f) override deadlines (d) in priority calculations
- Service failures (a), business impact (b), and no workaround (c) together trigger P0
- Deadlines (d) map to P2 when no higher-priority conditions exist
- Executive senders (e) are not explicitly prioritized in this case

## Execution Checklist
- Check if sender explicitly requests urgent/immediate action (f): "This is urgent. Please act immediately..." → **True**
- If f is true, assign **P0** immediately
- If f is false, check for stated deadline (d): "We have not agreed on a delivery date..." → **False**
- If d is false, check if customer's business is affected (b) and no workaround exists (c): 
  - b = True ("customer's work is blocked")
  - c = False ("workaround is available")
  - (b AND c) = False
- If all conditions fail, default to **P3**

## Cautions
- Prioritize urgent requests (f) over deadlines (d) even if deadline is explicitly stated
- Avoid assuming missing facts from email content (e.g., "no workaround" is explicitly stated)
- The presence of a service failure (a) or business impact (b) alone does not trigger P0 without the full condition set
- Default to P3 only when all conditions (a, b, c, d, e, f) are false

Current observations and environment feedback always override this skill.