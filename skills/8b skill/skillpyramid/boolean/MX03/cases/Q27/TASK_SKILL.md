# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies email urgency by evaluating service failures (a), customer impact (b), no workaround (c), deadlines (d), executive senders (e), or urgent requests (f) through a shared condition-evaluation framework.

## Possible Strategies
1. Check if **a** (service failure) is true → Assign **P0**
2. If **a** is false, check if **(b ∧ c) ∨ d** (customer impact + no workaround or deadline) → Assign **P1**
3. If **a** and **(b ∧ c) ∨ d** are false, check if **e ∨ f** (executive sender or urgent request) → Assign **P2**
4. Default to **P3** if all conditions are false

## Retrieved Lessons
- **condition-evaluation-priority**: Use strict condition order (a → (b ∧ c) ∨ d → e ∨ f) with priority mapping (P0-P3)
- **mx-mx03-h17**: Override to **P1** only when both **d** (deadline) and **f** (urgent request) are true
- **mx-mx03-h03**: Assign **P0** when **f** is explicitly stated, but defer to **a** if true

## Execution Checklist
- **Check a**: "internal processing service has failed" → **True**
- **Check b**: "customer's work is blocked" → **True**
- **Check c**: "no workaround available" → **True**
- **Check d**: "delivery must be completed by 09:00 on November 10" → **True**
- **Check e**: "sender is executive (Chief Operating Officer)" → **True**
- **Check f**: "explicit urgent request?" → **False** ("follow the usual schedule" implies standard process)

## Cautions
- **a** takes precedence over all other conditions
- **f** is explicitly false due to "follow the usual schedule" instruction
- **d** is true but overridden by **a** in the evaluation order
- **e** is true but irrelevant when **a** is true

Current observations and environment feedback always override this skill.