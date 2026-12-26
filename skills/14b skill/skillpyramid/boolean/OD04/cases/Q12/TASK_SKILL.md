# Promotion Rule Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six customer/order facts to select the first applicable promotion from four options.

## Possible Strategies
Evaluate conditions in sequence using the six facts (a-f), applying the first true condition. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **promotion-rule-evaluation**: Evaluates conditions with facts, ensuring all six are used exactly once across conditions.
- **promotion-evaluation-system-design**: Structured framework for conditions, ensuring sequential evaluation and exclusive fact usage.
- **promotion-evaluation-framework**: Uses six facts exactly once across conditions, applying the first matching promotion or defaulting to "No promotion".

## Execution Checklist
1. **Parse order facts**:
   - a: False (prior orders = 2)
   - b: False (membership = "Regular customer")
   - c: True (order_channel = "App")
   - d: False (subtotal = 86 CNY)
   - e: False (brands = "Third-party only")
   - f: True (order_day = "Saturday")

2. **Evaluate conditions in sequence**:
   - **Condition 1**: Likely `a AND b` → False (a and b are both false)
   - **Condition 2**: Likely `c AND e` → False (e is false)
   - **Condition 3**: Likely `d AND f` → False (d is false)

3. **Apply default**: All conditions are false, so apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order; fact reuse is invalid.
- Default applies only when all conditions fail.
- Ensure all six facts are used exactly once across conditions.

Current observations and environment feedback always override this skill.