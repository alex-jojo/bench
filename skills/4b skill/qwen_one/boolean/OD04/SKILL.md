

### Skill: Promotion Rules Based on Membership, Order Channel, Subtotal, and Day

**Conditions:**
1. **Double points** if the customer is a **Member** (`b`) and the order includes a **store-brand item** (`e`).
2. **CNY 20 off** if the **subtotal is ≥ CNY 200** (`d`) and the order does **not** include a store-brand item (`e` is false).
3. **Free shipping** if the order is placed on **Saturday or Sunday** (`f`).

**Default:** "No promotion" if none of the above conditions are met.

---

### Explanation:
- **Double points** apply to members who purchase store-brand items, regardless of order day or channel.
- **CNY 20 off** is available for non-store-brand items with a subtotal of at least CNY 200.
- **Free shipping** is offered on weekends, regardless of other factors.
- If none of the conditions are satisfied, the default "No promotion" applies.

**Unresolved Alternative:**  
The conditions for "CNY 20 off" (d and not e) may overlap with "Double points" (b and e), but the data shows that "CNY 20 off" can apply even when the customer is not a member, suggesting a possible exception or secondary rule not fully captured here. Further analysis of edge cases (e.g., non-members with store-brand items) is needed.