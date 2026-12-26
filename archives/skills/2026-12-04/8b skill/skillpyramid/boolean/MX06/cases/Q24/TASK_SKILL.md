# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) based on service failure, customer impact, deadline, executive sender, and urgent request conditions using standardized condition-evaluation logic.

## Possible Strategies
1. Evaluate conditions in sequence as defined by the organizational policy
2. Check for service failure (a) and customer impact (b) combination or no workaround (c) first
3. Verify presence of deadline (d) and executive sender (e) or urgent request (f)
4. Default to P3 if all conditions fail

## Retrieved Lessons
- Apply standardized condition-evaluation logic from condition-evaluation-logic skill
- Sequentially check conditions: (a AND b) OR c → P0, (d AND e) OR f → P1, e OR f → P2
- Use strict condition evaluation order as defined in the referenced skill
- Ensure each condition uses unique facts from a-f

## Execution Checklist
1. **Check Condition 1**: Is (a AND b) OR c true?
   - a = Service failure reported ✅
   - b = Customer business affected ❌
   - c = No workaround available ✅
   - (false AND true) OR true = true → **P0**

2. **Verify Conditions**: If Condition 1 is false, check:
   - d = Stated deadline ❌
   - e = Executive sender ✅
   - f = Urgent request ✅
   - (false AND true) OR true = true → **P1**

3. **Final Check**: If all previous conditions are false, check:
   - e = Executive sender ✅
   - f = Urgent request ✅
   - e OR f = true → **P2**

4. **Default**: If all conditions fail, use default **P3**

## Cautions
- Ensure conditions are evaluated in strict order (P0 > P1 > P2 > P3)
- Executive sender (e) and urgent request (f) only override if prior conditions fail
- Verify deadlines (d) and workarounds (c) explicitly as their absence may influence priority
- Do not override the referenced skill's condition-checking sequence

Current observations and environment feedback always override this skill.