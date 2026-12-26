

```markdown
# Promotion Rule Inference

**Skill for Future Cases:**
- **Condition 1:** If the customer is a **Member** (b) and has placed their **first order** (a), apply **CNY 20 off**.
- **Condition 2:** If the order includes a **store-brand item** (e) or was placed on **Saturday/Sunday** (f), apply **Double points**.
- **Condition 3:** If the **merchandise subtotal ≥ CNY 200** (d) **and** the order **does not include a store-brand item** (¬e), apply **Free shipping**.
- **Default:** If none of the above, apply **No promotion**.

**Instance-Specific Guidance:**
- **Priority:** Conditions are evaluated in the order listed above.
- **Key Exceptions:**
  - When **e** or **f** are true, **Double points** overrides **Free shipping** (e.g., H03, H17).
  - **CNY 20 off** applies only when **a** and **b** are true, regardless of **c** or **d** (e.g., H02, H04).
- **Unresolved Alternatives:**
  - Cases where **b** is true but **a** is false (e.g., H07) may require re-evaluation if **CNY 20 off** is applied despite **a** being false. This may indicate a missing condition or rule.
```