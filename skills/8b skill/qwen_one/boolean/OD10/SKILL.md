

The promotion logic is determined by a combination of conditions, with priority given to specific criteria. The key patterns observed from the historical data are:

1. **CNY 20 off** applies when the order is placed on **Saturday/Sunday (f)** and the customer is a **Member (b)**, **regardless of the subtotal**. This is supported by H03 and H16, where both met these conditions and received the correct label. However, H14 also met these conditions but was incorrectly labeled, suggesting an unresolved ambiguity (e.g., store-brand item exclusion or other hidden criteria).

2. **Double points** is triggered when the customer is a **Member (b)** and the order is placed via the **App (c)**. This aligns with H18 and H20, where these conditions were met and the correct label was "No promotion," indicating a possible contradiction or missing rule.

3. **Free shipping** applies if the **subtotal ≥ 200 (d)** and the order is via the **App (c)**. This is inferred from H13 and H14, though H14's incorrect label suggests additional constraints.

4. **No promotion** is the default when none of the above conditions are met. This is consistent across multiple instances where the conditions for other promotions were not satisfied.

### Skill for Future Cases
**Skill:**  
If the order is placed on **Saturday/Sunday (f)** and the customer is a **Member (b)**, apply **CNY 20 off**. If the customer is a **Member (b)** and the order is via the **App (c)**, apply **Double points**. If the **subtotal ≥ 200 (d)** and the order is via the **App (c)**, apply **Free shipping**. Otherwise, default to **No promotion**.

**Unresolved Alternatives:**  
- H14's incorrect label for "CNY 20 off" despite meeting all conditions (f, b, d) suggests an unaccounted factor (e.g., store-brand item exclusion).  
- Conflicts between H03/H16 (correct) and H14 (incorrect) for the same conditions indicate potential missing rules or data anomalies.  
- The role of the **store-brand item (e)** remains ambiguous, as it appears in some correct and incorrect cases.  

**Guidance:**  
Prioritize **Saturday/Sunday (f)** and **Member (b)** for **CNY 20 off**, but validate against other conditions (e.g., subtotal, channel) if discrepancies arise.