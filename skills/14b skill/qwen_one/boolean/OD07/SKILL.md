

### Skill Induction

**Reusable Skill: Promotion Selection Based on Order Attributes**

When evaluating promotions for an order, the following conditions are applied in order:

1. **First-time order via app or on weekend**  
   - If the customer has no prior orders (`a = true`) **and** the order was placed via the app (`c = true`) **or** on a weekend (`f = true`), apply **CNY 20 off**.

2. **Store-brand item and weekend purchase**  
   - If the order includes a store-brand item (`e = true`) **and** was placed on a weekend (`f = true`), apply **Double points**.

3. **High-value store-brand purchase**  
   - If the merchandise subtotal is ≥ CNY 200 (`d = true`) **and** the order includes a store-brand item (`e = true`), apply **Free shipping**.

If none of these conditions are met, apply **No promotion**.

---

### Supporting Evidence

- **H01, H04, H09, H06, H17, H20**: First-time orders with app or weekend placements trigger **CNY 20 off**.
- **H11, H12**: Store-brand items on weekends trigger **Double points**.
- **H18**: High-value store-brand purchases trigger **Free shipping**.
- **H05, H02**: Orders not meeting any conditions default to **No promotion**.

---

### Unresolved Alternatives

- **H12** contradicts the rule: It includes a store-brand item (`e = false`), but the correct answer was **Double points**, suggesting the weekend condition might override `e` in some cases.
- **H03** shows that **CNY 20 off** may take precedence over **Double points** when the order is first-time and weekend-based, despite including a store-brand item.