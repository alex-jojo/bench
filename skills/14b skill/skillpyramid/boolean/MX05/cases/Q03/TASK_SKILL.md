# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions: service failure + business impact + workaround availability, then deadlines, then executive sender/urgent request, defaulting to P3.

## Possible Strategies
1. Check if service failure (a), business impact (b), and workaround exists (¬c) → P0
2. If not, check if no workaround (c) or deadline (d) → P1
3. If not, check if executive sender (e) or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-ordered-conditions**: Conditions must be evaluated in strict order (P0 → P1 → P2 → P3)
- **Service-Failure-Business-Impact-No-Workaround-P0**: Immediate P0 only when a, b, and ¬c are all true
- **MX-mx05-h04**: Deadline (d) + executive sender (e) with non-urgent request (¬f) may still trigger P1 if business impact (b) is false

## Execution Checklist
1. Verify if **a (service failure)**, **b (business impact)**, and **¬c (workaround exists)** are all true → assign **P0**
2. If not, check if **c (no workaround)** or **d (deadline)** is true → assign **P1**
3. If not, check if **e (executive sender)** or **f (urgent request)** is true → assign **P2**
4. If none apply, assign **P3** (default)

## Cautions
- Evaluation must follow strict order: P0 → P1 → P2 → P3
- Do not assume urgency (e/f) overrides conditions unless no higher-priority conditions are met
- A deadline (d) alone can trigger P1 even without business impact (b) if workaround exists (¬c)
- Executive sender (e) only escalates to P2 when no higher conditions apply

Current observations and environment feedback always override this skill.