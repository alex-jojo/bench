

```markdown
# Promotion Decision Skill

## Conditions Evaluation Order
1. **(b and c)**: If true, apply **"CNY 20 off"** (Member + App)
2. **(a and d)**: If true, apply **"Double points"** (First order + Subtotal ≥200)
3. **(e and f)**: If true, apply **"Free shipping"** (Store-brand + Weekend)
4. Default: **"No promotion"**

## Instance-Specific Guidance
- **CNY 20 off** applies when the customer is a **Member** and ordered via the **App**.
- **Double points** applies when the order is a **first order** and the subtotal is ≥ CNY 200.
- **Free shipping** applies when the order includes a **store-brand item** and was placed on **Saturday/Sunday**.
- If none of the above conditions are met, the default **"No promotion"** applies.

## Unresolved Alternatives
- The condition for **"Double points"** could also involve **a (first order)** and **b (member)**, but the correct application here relied on **b and c**.
- The condition for **"Free shipping"** could also involve **e (store-brand)** and **f (weekend)**, but the exact condition order may vary.
- The promotion for **"CNY 20 off"** could also depend on **d (subtotal)** or **c (app)** alone, but the correct application here required **b and c**.

## Key Conflicts
- **"Double points"** and **"CNY 20 off"** both apply to different combinations of facts, but the first true condition in the order determines the outcome.
- **"Free shipping"** is triggered by **e and f**, but other combinations (e.g., **d and f**) may also apply in different scenarios.

## Final Note
The promotion is determined by the first true condition in the specified order. Always evaluate the conditions in sequence, and apply the corresponding promotion for the first true condition. If no conditions are met, default to **"No promotion"**.
```