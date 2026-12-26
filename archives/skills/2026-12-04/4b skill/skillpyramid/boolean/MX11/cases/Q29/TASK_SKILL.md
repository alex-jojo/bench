# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
1. Evaluate conditions in order (a, b, c, d, e, f) to determine the first true condition.
2. If no conditions apply, default to P3.
3. Use executive urgency override logic when e and f are true with a, b, c, d false.

## Retrieved Lessons
- MX-mx11-h17: Service failure, deadline, executive, urgent conditions
- MX-mx11-h11: Executive urgency override logic
- MX-mx11-h19: Workaround, deadline, executive conditions
- MX-mx11-h12: Service failure, deadline, executive conditions
- mx-mx11-h05-revised: Executive urgency override and workaround conditions
- executive-urgent-priority-override: Executive urgency override logic

## Execution Checklist
- Check if service failure (a) is reported: [false]
- Check if customer's business is affected (b): [false]
- Check if no workaround is available (c): [false]
- Check if deadline is stated (d): [false]
- Check if sender is executive (e): [false]
- Check if urgent request is explicit (f): [false]
- If any condition is true, assign priority based on first true condition:
  - a → P0
  - b → P0
  - c → P2
  - d → P0
  - e and f true with a,b,c,d false → P2
- If none apply, default to P3

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Default to P3 only when all six facts are false
- Executive urgency override only applies when e and f are true with a,b,c,d false
- Always verify that all six facts are considered before applying default
- The sender's request to follow usual schedule (f false) overrides any implied urgency