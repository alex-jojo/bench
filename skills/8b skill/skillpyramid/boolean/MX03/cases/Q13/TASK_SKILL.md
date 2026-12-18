# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies email urgency by evaluating service failures (a), deadlines (d), executive senders (e), and urgent requests (f) through a shared condition-evaluation framework.

## Possible Strategies
1. Check if service failure (a) is reported
2. If not, evaluate if deadline (d) exists or no workaround (c) is needed
3. If neither, check for executive sender (e) or urgent request (f)
4. Default to P3 if all conditions are false

## Retrieved Lessons
- mx-email-priority-assessment: Use standardized condition evaluation hierarchy
- mx-mx03-h17: Handle deadline (d) and urgent request (f) co-occurrence explicitly
- mx-mx03-h03: Prioritize explicit urgent requests (f) as P0
- condition-evaluation-priority: Follow strict condition order (a → (b ∧ c) ∨ d → e ∨ f)

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
2. **Evaluate deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True** (but a is already true)
3. **Check executive sender (e)**: "sender is Chief Operating Officer" → **True** (but a is already true)
4. **Verify urgent request (f)**: "Please follow up on the usual schedule" → **False** (no explicit urgency)
5. **Apply priority mapping**: 
   - Condition **a** is true → **Assign P0**
   - Deadline (d) and no workaround (c) are secondary factors
   - Executive sender (e) and urgent request (f) are lower priority

## Cautions
- Conditions must be evaluated in strict order (a → (b ∧ c) ∨ d → e ∨ f)
- Avoid assuming missing facts (e.g., customer impact b is false)
- Handle executive sender (e) as P2 only if prior conditions are false
- Do not override condition evaluation order for deadline (d) or urgent request (f) unless explicitly stated

Current observations and environment feedback always override this skill.