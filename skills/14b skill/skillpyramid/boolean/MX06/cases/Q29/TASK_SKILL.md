# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency using a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign priority labels (P0-P3).

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check for service failure (a) and business impact (b) → P0
2. Check for deadline (d) and urgent request (f) → P1
3. Check for executive sender (e), business impact with no workaround (b ∧ c), or deadline with urgent request (d ∧ f) → P2
4. Default to P3 if no conditions match

## Retrieved Lessons
- From `email-priority-hierarchical-evaluation`: Conditions must be evaluated in strict precedence order (P0 > P1 > P2 > P3)
- From `MX-mx06-h06`: When service failure (a) is true but business impact (b) is false, priority is P2 (not P1)
- From `MX-mx06-h16`: Executive sender (e) with service failure (a) and deadline (d) warrants P1 even if customer is unaffected

## Execution Checklist
1. Confirm service status: Check if email reports service failure (a)
2. Verify business impact: Check if customer's work is affected (b)
3. Check workaround availability: Confirm if workaround exists (¬c)
4. Identify deadlines: Check for explicit deadline statement (d)
5. Verify sender role: Check if sender is executive (e)
6. Check urgency request: Confirm if email explicitly requests urgent action (f)
7. Apply hierarchy:
   - If a ∧ b → P0
   - Else if d ∧ f → P1
   - Else if e ∨ (b ∧ c) ∨ (d ∧ f) → P2
   - Else → P3

## Cautions
- Conditions must be evaluated in strict sequence; earlier matches override later ones
- Executive sender (e) does not override P0/P1 conditions
- "Follow usual schedule" explicitly negates urgent request (f)
- Default to P3 only when all conditions are false
- Do not assume executive status unless explicitly stated

Current observations and environment feedback always override this skill.