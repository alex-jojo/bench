

```markdown
**Combined Skill for Promotion Selection:**

- **Ordered Conditions and Labels:**
  1. **Condition 1:** `c AND d` (App + subtotal ≥ CNY 200) → **"Free shipping"**
  2. **Condition 2:** `b AND c` (Member + app) → **"Double points"**
  3. **Condition 3:** `e OR f` (Store-brand item OR weekend order) → **"CNY 20 off"**
  - **Default:** **"No promotion"** (if all conditions fail)

- **Key Observations:**
  - **Condition 1** takes precedence for **"Free shipping"** when the order is placed via the app (`c`) and meets the subtotal threshold (`d`). This aligns with H08, H09, and H18.
  - **Condition 2** applies for **"Double points"** if the customer is a member (`b`) and placed the order via the app (`c`), as in H11 and H18.
  - **Condition 3** triggers **"CNY 20 off"** if the order includes a store-brand item (`e`) or was placed on a weekend (`f`), as in H01, H05, and H07.
  - All six facts (`a`, `b`, `c`, `d`, `e`, `f`) are used exactly once across the three conditions.

- **Unresolved Conflicts:**
  - **H16** conflicts with this structure: If `c AND d` is true (Condition 1), the promotion should be **"Free shipping"**, but the feedback indicates **"No promotion"**. This suggests that **Condition 3** might involve `d AND NOT f` instead of `e OR f`, or that `a` (first order) plays a role in overriding promotions (as in H11).
  - **H14** implies that **weekend orders (`f`)** are critical for promotions, but **Condition 3** includes `f` as a standalone trigger. Further data is needed to confirm if `f` alone can trigger promotions without `e`.

- **Instance-Specific Guidance:**
  - Prioritize **Condition 1** (`c AND d`) for **"Free shipping"**.
  - If Condition 1 is false, check **Condition 2** (`b AND c`) for **"Double points"**.
  - If Conditions 1 and 2 are false, apply **Condition 3** (`e OR f`) for **"CNY 20 off"**.
  - If none apply, default to **"No promotion"**.
```