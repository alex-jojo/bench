# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using structured condition checks for service failures, business impacts, and urgency indicators.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and workaround exists (¬c) → P0
2. Check if no workaround (c) or deadline (d) → P1
3. Check if executive sender (e) or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From "Service-Failure-Business-Impact-No-Workaround-P0": Assign P0 only when a, b, and ¬c are explicitly true
- From "email-priority-evaluation-framework": Use hierarchical condition checks in strict order (P0 → P1 → P2 → P3)
- From "priority-evaluation-ordered-conditions": Conditions must be evaluated sequentially with explicit boolean logic

## Execution Checklist
1. Parse email for service failure (a) status
2. Confirm if customer business is affected (b)
3. Check workaround availability (c)
4. Identify deadline (d) if stated
5. Verify sender role (e) and urgency request (f)
6. Apply priority rules in sequence:
   - If (a ∧ b ∧ ¬c) → P0
   - Else if (c ∨ d) → P1
   - Else if (e ∨ f) → P2
   - Else → P3

## Cautions
- Requires accurate parsing of all six facts (a-f) from email content
- Urgency requests (f) must be distinguished from routine requests
- Executive sender (e) only affects priority if no higher conditions apply
- Deadlines (d) alone do not trigger P0 unless combined with service failure and business impact

Current observations and environment feedback always override this skill.