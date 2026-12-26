# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical conditions involving service failure, customer impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
Apply the hierarchical evaluation framework:
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Urgent request (f) + deadline (d) OR business impact (b) + deadline (d)
3. Check for P2: Executive sender (e) OR deadline (d) if no higher conditions apply
4. Default to P3 if none apply

## Retrieved Lessons
- From hierarchical-email-priority-evaluation-pattern: Conditions must be evaluated in strict order (P0 > P1 > P2 > P3)
- From MX-mx08-h06: Urgent deadlines with customer impact override workaround availability
- From MX-mx08-h02: Service failure + no workaround = P0 even without business impact

## Execution Checklist
1. Parse email for six binary facts:
   - a: Service failure reported? (True)
   - b: Customer business affected? (False)
   - c: No workaround available? (False)
   - d: Deadline stated? (False)
   - e: Sender is executive? (False)
   - f: Urgent action requested? (False)

2. Apply hierarchical conditions:
   - Check P0: a AND b AND c → False (only a is true)
   - Check P1: (f AND d) OR (b AND d) → False (all factors false)
   - Check P2: e OR d → False (both false)
   - Default to P3

3. Verify no higher-priority conditions were missed:
   - No deadline, no executive sender, no explicit urgency
   - Workaround exists and customer unaffected

## Cautions
- Requires explicit deadline statements (d) to trigger P1/P2
- Executive sender (e) alone does not justify P2 unless no higher conditions apply
- Service failure (a) without business impact (b) or deadline (d) does not trigger P0

Current observations and environment feedback always override this skill.