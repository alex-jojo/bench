# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) - if true, assign P0
2. Check if customer's business is affected (b) - if true, assign P1
3. Check if no workaround is available (c) - if true, assign P2
4. Check if deadline is stated (d) - if true, assign P0
5. Check if sender is executive (e) - if true, assign P1
6. Check if explicit urgent action is requested (f) - if true, assign P0
7. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- MX-mx04-h05: Default priority (P3) applies when no critical factors are present
- MX-mx04-h01: Executive status (e) overrides default priority when true
- MX-mx04-h10: Service failure (a) and executive status (e) interact to determine priority

## Execution Checklist
1. Check if email reports service failure (a): false
2. Check if customer's business is affected (b): false
3. Check if no workaround is available (c): false
4. Check if deadline is stated (d): false
5. Check if sender is executive (e): false
6. Check if explicit urgent action is requested (f): false
7. All conditions false → Assign default priority P3

## Cautions
- Conditions must be evaluated in strict order of precedence
- Executive status (e) only overrides when other conditions are false
- Ensure email content accurately reflects all relevant conditions
- Current observations and environment feedback always override this skill