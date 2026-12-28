# Promotion Chooser

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
Evaluate conditions in order: 
1. **a** (first order) → "Double points"
2. **d** (subtotal ≥ CNY 200) → "CNY 20 off"
3. **e** (store-brand item) → "CNY 20 off"
4. **f** (Saturday) → "Free shipping"
Default: "No promotion"

## Retrieved Lessons
- **OD-od02-h11**: First true condition (e or f) determines promotion; "Double points" is prioritized over "CNY 20 off" when e is true.
- **OD-od02-h03**: Store-brand item (e) directly triggers "CNY 20 off".
- **OD-od02-h14**: Subtotal ≥ 200 (d) and store-brand item (e) together trigger "Double points".
- **OD-od02-h05**: Subtotal ≥ 200 (d) alone triggers "CNY 20 off".

## Execution Checklist
1. **Check if a is true** (first order):  
   - If true → Apply **"Double points"**.
2. **Else, check if d is true** (subtotal ≥ CNY 200):  
   - If true → Apply **"CNY 20 off"**.
3. **Else, check if e is true** (store-brand item):  
   - If true → Apply **"CNY 20 off"**.
4. **Else, check if f is true** (Saturday):  
   - If true → Apply **"Free shipping"**.
5. **Else → Apply "No promotion"**.

## Cautions
- Conditions must be evaluated in the specified order (a → d → e → f).
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Feedback overrides the skill; verify the condition order if ambiguity exists.