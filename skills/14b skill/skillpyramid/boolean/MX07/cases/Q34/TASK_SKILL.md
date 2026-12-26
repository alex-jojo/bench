# Email Priority Assignment Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the urgency priority (P0-P3) of an email by evaluating three ordered conditions in sequence, with higher-priority conditions overriding lower ones.

## Possible Strategies
Evaluate conditions in strict order:
1. **P0:** Service failure (a) alone triggers P0.
2. **P1:** If no service failure, check for (b AND c) or d (deadline).
3. **P2:** If no higher conditions, check for e (executive) AND f (urgent request).
4. **P3:** Default if none apply.

## Retrieved Lessons
- **condition-based-email-priority-assignment:** Service failure (a) alone triggers P0, overriding all other conditions.
- **hierarchical-email-priority-rule-system:** Conditions must be evaluated strictly in sequence, with no backtracking.
- **MX-mx07-h05:** Business impact (b) and no workaround (c) together trigger P1 if a is false.
- **MX-mx07-h02:** Executive sender (e) with urgent request (f) triggers P0, but only if higher conditions fail.

## Execution Checklist
1. **Check for service failure (a):** 
   - If true, assign **P0** immediately.
   - If false, proceed to next condition.
2. **Check for (b AND c) or d:**
   - If true, assign **P1**.
   - If false, proceed to next condition.
3. **Check for e AND f:**
   - If true, assign **P2**.
   - If false, assign **P3** by default.
4. **Verify sender request:** 
   - "Follow the usual schedule" explicitly negates f (urgent request).

## Cautions
- **Strict order:** Never evaluate conditions out of sequence (e.g., do not check for e AND f before a).
- **Deadline (d) alone:** Triggers P1 only if a is false.
- **Executive sender (e):** Only affects priority if higher conditions (a, b/c, d) are false.
- **"Usual schedule" language:** Explicitly overrides urgent request (f) even if e is true.

Current observations and environment feedback always override this skill.