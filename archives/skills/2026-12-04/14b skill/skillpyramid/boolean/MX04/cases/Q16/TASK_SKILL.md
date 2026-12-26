# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0: service failure + business impact + no workaround
2. Check for P1: business impact OR no workaround OR deadline
3. Check for P2: executive sender OR urgent request
4. Default to P3 if none apply

## Retrieved Lessons
- From *hierarchical-email-priority-evaluation*: Conditions must be evaluated in exact sequence with higher priorities overriding lower ones. P0 requires all three factors (a, b, c) to be true.
- From *email-priority-determination*: P1 is triggered by any of b, c, or d being true, even if other factors like f are also present.
- From *MX-mx04-h09*: When service failure blocks the customer but a workaround exists (a=true, b=true, c=false), prioritize as P1 regardless of deadlines or urgency requests.

## Execution Checklist
1. Parse email content to identify all six facts (a-f):
   - a: Service failure reported?
   - b: Customer's business affected?
   - c: No workaround available?
   - d: Deadline stated?
   - e: Sender is executive?
   - f: Urgent action requested?
2. Evaluate conditions in strict order:
   - If a AND b AND c → assign **P0**
   - Else if b OR c OR d → assign **P1**
   - Else if e OR f → assign **P2**
   - Else → assign **P3**
3. Confirm that higher conditions override lower ones (e.g., P0 overrides P1/P2/P3)

## Cautions
- Requires accurate parsing of email content to identify all six facts
- Sender role interpretation may influence urgency (e.g., "Project Specialist" ≠ "Executive")
- Default P3 only applies when **no conditions** (a-f) are met
- Explicit urgent requests (f) only trigger P2 if no higher conditions are met

Current observations and environment feedback always override this skill.