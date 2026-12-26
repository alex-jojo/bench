# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical condition evaluation system based on service status, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Deadline (d) OR executive sender (e) OR explicit urgency request (f)
3. Default to P3 if no conditions apply

## Retrieved Lessons
- From mx-priority-evaluation-framework: Strict hierarchical evaluation order (P0 > P1 > P3) with mutually exclusive condition groups
- From MX-mx04-h06: Service failure + business impact + no workaround = P0
- From MX-mx04-h15: Business impact (b) is a critical override factor when determining priority
- From MX-mx04-h20: Deadline (d) + no workaround (c) can trigger P1 even without service failure

## Execution Checklist
1. [Check a] Is there a service failure? (Look for "service failed" or similar)
2. [Check b] Is the customer's business affected? (Look for "work blocked" or "impact")
3. [Check c] Is no workaround available? (Look for "no workaround" or "no alternative")
4. If a, b, c all true → Assign P0
5. If not, check:
   - [Check d] Is there a stated deadline? (Any mention of "by [date]")
   - [Check e] Is sender an executive? (Titles like "VP", "Director")
   - [Check f] Explicit urgency request? ("urgent", "immediately", "ASAP")
6. If d, e, or f true → Assign P1
7. If none apply → Assign P3

## Cautions
- Business impact (b) is a critical factor that can override other conditions
- Explicit urgency requests (f) take precedence over deadlines (d) when evaluating P1
- Ensure all six facts (a-f) are evaluated exactly once
- Sender role (e) only matters if explicitly executive
- Default to P3 only when no conditions apply

Current observations and environment feedback always override this skill.