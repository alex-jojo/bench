# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion from the available options based on the order's conditions and default rules.

## Possible Strategies
Evaluate the three ordered conditions in sequence. If any condition is met, apply the corresponding promotion. If none are met, use the default "No promotion".

## Retrieved Lessons
- **OD-od02-h12**: Applies "Free shipping" if the order includes a store-brand item (e) or was placed on a weekend (f). These conditions are evaluated first.
- **OD-od02-h18**: Uses conditions a (first order), d (subtotal ≥200), and e (store-brand item) to determine promotions. However, this is secondary to conditions involving e or f.
- **Promotion-CNY20off-Conditions**: Evaluates conditions (a AND c), (b OR d), (e OR f). This is relevant when conditions involving e or f are true.

## Execution Checklist
1. **Check for store-brand item (e) or weekend placement (f)**:
   - If either is true, apply **"Free shipping"** (per OD-od02-h12).
2. **If no conditions above are met**:
   - Evaluate the next condition: **first order (a)**. If true, apply **"Double points"** (per OD-od02-h19).
   - If false, check **subtotal ≥200 (d)**. If true, apply **"CNY 20 off"** (per Promotion-CNY20off-Conditions).
   - If all conditions fail, default to **"No promotion"**.

## Cautions
- **Conditions are evaluated in strict order**: Earlier conditions override later ones.
- **"Free shipping" takes precedence** if e or f is true, even if other conditions like a or d are also met.
- **Membership status (b) and order channel (c)** affect eligibility for certain promotions but are not directly tied to the default rule.
- **Feedback validation** is critical: If "Free shipping" is ruled out by feedback, reassess conditions in order.