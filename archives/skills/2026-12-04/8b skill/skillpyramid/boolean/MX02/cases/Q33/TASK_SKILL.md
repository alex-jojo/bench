# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, no workaround, urgent action, executive sender, and deadline presence.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) - both true → **P0**
2. If not, check for no workaround (c) → **P2**
3. If not, check for deadline (d), executive sender (e), or urgent request (f) → **P1**
4. Default → **P3**

## Retrieved Lessons
- **mx-mx02-h06**: Service failure (a) and customer impact (b) trigger P0
- **priority-determinant-e-d**: Executive sender (e) or deadline (d) set P1
- **mx-mx02-h16**: "No workaround" (c) overrides all other conditions

## Execution Checklist
- **Check service failure (a)**: "internal processing service has failed" ✅
- **Check customer impact (b)**: "customer has confirmed their work is blocked" ✅
- **Check no workaround (c)**: "currently no workaround available" ✅
- **Check deadline (d)**: "no agreed delivery date" ❌
- **Check executive sender (e)**: "Chief Operating Officer" ✅
- **Check urgent action (f)**: "This is urgent. Please act immediately" ✅

## Cautions
- Conditions are evaluated in strict order: a+b > c > d/e/f
- "No workaround" (c) is an absolute override
- Executive sender (e) and urgent request (f) only apply if prior conditions are false
- Deadline (d) is only evaluated if all prior conditions are false

Current observations and environment feedback always override this skill.