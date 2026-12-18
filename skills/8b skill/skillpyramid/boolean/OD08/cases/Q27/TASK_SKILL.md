# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a predefined set of conditions, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Identify the truth values of all six facts (a-f) from the order details.
2. Evaluate the three conditions in sequence to find the first true condition.
3. Map the first true condition to its corresponding promotion.
4. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od08-h17**: Feedback rules out "Double points" as a valid option, narrowing the correct label to "CNY 20 off" or "No promotion".
- **OD-od08-h04**: Store-brand item (e) is a critical condition when other facts are false, but in this case, a and b are also true.
- **OD-od08-h02**: Subtotal (d) and app (c) are common condition triggers, but they are false here.
- **OD-od08-h07**: Conditions involving subtotal (d) or store-brand item (e) are prioritized, but d is false and e is true.

## Execution Checklist
- **Step 1**: Confirm the truth values of all six facts:
  - a (first order): **True**
  - b (membership): **True**
  - c (app): **False** (order via website)
  - d (subtotal ≥200): **False** (86 CNY)
  - e (store-brand item): **True**
  - f (Saturday/Sunday): **False** (Wednesday)
- **Step 2**: Evaluate conditions in sequence:
  - Condition 1: Likely combines a, b, and c → **False** (c is false)
  - Condition 2: Likely combines d and e → **False** (d is false)
  - Condition 3: Likely checks f → **False**
- **Step 3**: Since all conditions are false, default to **"No promotion"**.

## Cautions
- Assumes conditions are evaluated in the specified order; incorrect feedback may require re-evaluating condition mappings.
- The presence of e (store-brand item) could trigger a promotion if conditions are structured differently, but current facts do not confirm this.
- Feedback rules out "Double points" and "CNY 20 off" based on subtotal and condition order, leaving "No promotion" as the most plausible default.

Current observations and environment feedback always override this skill.