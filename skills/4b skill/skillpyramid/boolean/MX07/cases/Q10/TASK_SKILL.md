# Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
Check conditions in order (a, b, c, d, e, f) to determine priority. If none apply, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in sequence, with urgent requests (f) overriding all except service failure (a).
- **MX-mx07-h05**: Ensures deadlines (d) and executive status (e) have priority over customer impact (b).
- **MX-mx07-h06**: Prioritizes workaround availability (c) over customer impact (b).

## Execution Checklist
1. **Check a (Service failure reported)**: False (service is running normally).
2. **Check b (Customer business affected)**: True (customer's work is blocked).
3. **Check c (No workaround available)**: False (workaround is available).
4. **Check d (Deadline stated)**: False (no agreed deadline).
5. **Check e (Sender is executive)**: True (sender is Chief Operating Officer).
6. **Check f (Urgent request explicitly made)**: True ("This is urgent. Please act immediately...").

**Priority Assignment**:
- **b** is true, so priority is **P1**.
- However, **f** (urgent request) overrides all conditions except service failure (a). Since **a** is false, **f** takes precedence, overriding **b**.
- **f** is true and checked after **b**, but per rules, urgent requests override all conditions. Thus, **P0** is the correct priority.

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Urgent requests (f) override all conditions except service failure (a).
- Ensure deadlines (d) and executive status (e) are checked before customer impact (b).
- Current observations and environment feedback always override this skill.