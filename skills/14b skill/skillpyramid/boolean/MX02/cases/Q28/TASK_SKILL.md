# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using structured evaluation of service failures, business impact, and explicit urgency markers.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure + business impact combinations
2. Verify workaround availability status
3. Confirm deadline or executive request presence

## Retrieved Lessons
- From mx-email-priority-evaluation-schema: Conditions must be evaluated in strict order (1 → 2 → 3) with facts used exactly once
- From MX-mx02-h04: Deadline (d) alone does not justify P1 unless paired with urgent factors (a, b, c, e, or f)
- From MX-mx02-h11: P0 requires simultaneous service failure (a), business impact (b), and no workaround (c)

## Execution Checklist
1. Identify facts from email content:
   - a = Service failure (true)
   - b = Business impact (false)
   - c = No workaround (false)
   - d = Deadline specified (false)
   - e = Executive sender (uncertain - Project Specialist may not qualify)
   - f = Urgent request (false)

2. Evaluate conditions in order:
   - Condition 1: (a AND b AND c) → false
   - Condition 1: (a AND b) → false
   - Condition 1: (d AND f) → false
   - Condition 1: (c AND d) → false
   - Condition 1: (e AND f) → false

   - Condition 2: (e AND f) → false
   - Condition 2: (c AND d) → false
   - Condition 2: f → false

   - Condition 3: d → false
   - Condition 3: e → uncertain

3. Default to P3 when all conditions fail

## Cautions
- Requires explicit deadline statements, not implied urgency
- Executive status (e) must be explicitly confirmed
- Service failure (a) alone does not justify high priority without business impact (b) or workaround absence (c)
- Project Specialist role may not qualify as executive (e) unless explicitly stated

Current observations and environment feedback always override this skill.