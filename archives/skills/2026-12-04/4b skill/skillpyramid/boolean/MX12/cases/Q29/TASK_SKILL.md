# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if service failure (a = true) → P0
2. Check if customer affected (b = true) and no workaround (c = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. Default to P3 if none of the above apply

## Retrieved Lessons
- **MX-mx12-h04**: No workaround (c = true) → P2, but in this case c = false.
- **MX-mx12-h11**: Conditions evaluated in strict order.
- **MX-mx12-h13**: Executive sender (e = true) or urgent request (f = true) → P2 if a = true and b = false.
- **MX-mx12-h19**: Standardized condition logic for service failures and deadlines.

## Execution Checklist
- **Check a**: Service failure? (False: "service is running normally")
- **Check b**: Customer affected? (False: "customer's work is unaffected")
- **Check c**: No workaround? (False: "workaround is available")
- **Check d**: Deadline? (False: "no agreed date")
- **Check e**: Executive? (False: "Project Specialist")
- **Check f**: Urgent request? (False: "follow usual schedule")

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Default (P3) applies only when all conditions are false.
- Ensure all six facts (a-f) are used exactly once across conditions.
- The sender's role (e) and urgency (f) do not override other conditions unless explicitly stated.