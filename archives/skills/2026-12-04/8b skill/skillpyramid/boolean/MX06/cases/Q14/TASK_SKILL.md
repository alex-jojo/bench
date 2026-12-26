# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on service failure, customer impact, urgency, and organizational policy.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if (service failure AND customer impact) OR no workaround → P0
2. If false, check if (deadline AND executive sender) OR urgent request → P1
3. If false, check if executive sender OR urgent request → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **Condition-evaluation-logic**: Prioritize based on first true condition from a-f
- **mx-mx06-h03**: Urgent requests (f) alone do not override other conditions
- **condition-evaluation-priority**: Maintain strict condition evaluation order

## Execution Checklist
1. **Check service failure (a)**: "internal processing service is running normally" → **false**
2. **Check customer impact (b)**: "customer's work is blocked" → **true**
3. **Check no workaround (c)**: "no workaround available" → **true**
4. **Check deadline (d)**: "no delivery date or completion deadline" → **false**
5. **Check executive sender (e)**: "Project Specialist" → **false**
6. **Check urgent request (f)**: "This is urgent. Please act immediately" → **true**

**Priority Calculation**: 
- Condition 1: (a AND b) OR c → (false AND true) OR true → **true** → **P0**

## Cautions
- Always evaluate conditions in strict order (a-f)
- Urgent requests (f) do not override earlier true conditions
- Default to P3 only when all conditions are false
- Verify "no workaround" (c) and "customer impact" (b) explicitly

Current observations and environment feedback always override this skill.