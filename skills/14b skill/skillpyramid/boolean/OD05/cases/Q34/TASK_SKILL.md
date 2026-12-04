# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating three ordered conditions composed of facts a-f, selecting the first true condition. If none match, apply the default "No promotion".

## Possible Strategies
1. **Parse order data** to identify truth values of facts a-f (first order, membership status, app channel, subtotal ≥ CNY 200, store-brand item, weekend order).
2. **Evaluate conditions in a predefined priority order** (based on retrieved skills: likely (b AND c) → "Double points", d → "CNY 20 off" or "Free shipping", (e OR f) → "Free shipping").
3. **Select the first matching promotion** from the hierarchy. If no conditions match, apply "No promotion".

## Retrieved Lessons
- **promotion-evaluation-abstract-framework**: Conditions must be evaluated in sequence, with fallback to "No promotion" if no conditions match.
- **OD-od05-h17**: Subtotal ≥ CNY 200 (d) may trigger "Free shipping" if it's the first true condition.
- **OD-od05-h13**: Subtotal ≥ CNY 200 (d) may trigger "CNY 20 off" if it's the first true condition.

## Execution Checklist
1. **Identify facts**:
   - a: False (prior orders = 2)
   - b: True (member)
   - c: False (order channel = Website)
   - d: True (subtotal = CNY 218)
   - e: False (third-party brands)
   - f: False (order day = Wednesday)

2. **Evaluate conditions in order**:
   - **Condition 1**: (b AND c) → False (c is false)
   - **Condition 2**: d → True (subtotal ≥ CNY 200)
   - **Condition 3**: (e OR f) → False (both false)

3. **Apply promotion**:
   - If **Condition 2 (d)** is the first true condition, apply "CNY 20 off" or "Free shipping" based on the store's rule mapping. 
   - If **Condition 2** is mapped to "CNY 20 off" (as in OD-od05-h13), select this.
   - If **Condition 2** is mapped to "Free shipping" (as in OD-od05-h17), select this.

4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- **Condition order is critical**. The mapping between conditions and promotions depends on the store's predefined hierarchy, which may not be explicitly documented.
- **Default is only used** when all conditions are false.
- **Facts must be used exactly once** across the three conditions (no repetition).
- **Ambiguity in promotion mapping** exists (d could trigger "CNY 20 off" or "Free shipping"). Use the most recent or relevant example from retrieved skills (e.g., OD-od05-h17 suggests "Free shipping" for d).

Current observations and environment feedback always override this skill.