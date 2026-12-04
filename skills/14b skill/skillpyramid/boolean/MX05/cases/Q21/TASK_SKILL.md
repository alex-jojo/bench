# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating conditions: service failure + business impact + workaround availability, then deadline or workaround absence, then executive sender or urgent request, defaulting to P3.

## Possible Strategies
Apply ordered condition checks:
1. If service failure (a), business impact (b), and workaround exists (¬c) → P0
2. If no workaround (c) or deadline (d) → P1
3. If executive sender (e) or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-ordered-conditions**: Defines strict evaluation order and mapping of conditions to priorities.
- **Service-Failure-Business-Impact-No-Workaround-P0**: Emphasizes immediate P0 assignment when service failure, business impact, and no workaround are all confirmed.
- **MX-mx05-h15**: Confirms that when deadline (d) is true but no urgent request (f) is made, P1 may not apply if higher conditions are unmet.

## Execution Checklist
1. **Check P0 Conditions**:
   - Service failure (a) is true?
   - Business impact (b) is true?
   - Workaround exists (¬c) is true?
   - If all true → assign **P0**

2. **Check P1 Conditions**:
   - No workaround (c) is true?
   - Deadline (d) is stated?
   - If either true → assign **P1**

3. **Check P2 Conditions**:
   - Sender is executive (e) is true?
   - Sender explicitly requests urgent action (f) is true?
   - If either true → assign **P2**

4. **Default to P3** if none of the above conditions are met.

## Cautions
- Must strictly follow evaluation order: P0 → P1 → P2 → P3.
- Workaround availability (c) must be explicitly confirmed (not assumed).
- Executive sender (e) alone may trigger P2 even without urgent request (f).
- Do not assume urgency (e/f) overrides conditions unless higher-priority conditions are unmet.

Current observations and environment feedback always override this skill.