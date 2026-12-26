# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured hierarchy of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Apply hierarchical condition checks in sequence:
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Urgent request (f) + deadline (d) OR business impact (b) + deadline (d)
3. Check for P2: Executive sender (e) OR deadline (d) if P0/P1 not met
4. Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Confirms evaluation order (P0 > P1 > P2 > P3) and condition combinations (e.g., a+b+c = P0, f+d = P1)
- **MX-mx08-h06**: Urgent deadlines and business impact override workaround availability for higher priority
- **MX-mx08-h02**: Service failure + no workaround = P0 regardless of business impact

## Execution Checklist
1. **Identify service failure status** (a): Check if email reports service failure
2. **Check business impact** (b): Confirm if customer's work is affected
3. **Assess workaround availability** (c): Verify if no workaround is available
4. **Verify deadline existence** (d): Look for stated deadlines
5. **Determine sender role** (e): Check if sender is an executive
6. **Evaluate urgency request** (f): Confirm explicit urgent action request

Apply conditions in order:
- If a (service failure), b (business impact), and c (no workaround) are all true → **P0**
- Else if (f (urgent) AND d (deadline)) OR (b (business impact) AND d (deadline)) → **P1**
- Else if e (executive) OR d (deadline) → **P2**
- Else → **P3**

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Do not assume urgency (f) is implied; it must be explicitly stated
- Executive sender (e) alone does not trigger P1 unless paired with other conditions
- Workaround availability (c) only affects P0 evaluation

Current observations and environment feedback always override this skill.