

# Decision Procedure for Promotion Application

**Conditions and Labels:**
1. **(a AND d)** → "Double points"  
2. **(b AND f)** → "CNY 20 off"  
3. **(c AND e)** → "Free shipping"  
4. **Default**: "No promotion" (applies if none of the above conditions are met)

---

## **Guidance and Precedence**
Evaluate the three conditions in order. The first true condition determines the promotion. If all are false, apply the default.

---

## **Key Conflicts and Unresolved Alternatives**
- **Contradictions with Other Sources**:
  - Multiple sources (e.g., H01, H07, H14) suggest **(d AND e)** or **(c AND e)** could trigger "CNY 20 off" or "Free shipping", conflicting with this structure.
  - Sources like H02, H10, and H18 imply **(b AND c)** → "CNY 20 off", which is not captured here.
  - H15 and H12 suggest **(f)** or **(e)** alone might trigger "Free shipping", while this structure requires **(b AND f)**.

- **Unresolved Priority Order**:
  - No explicit precedence is defined between the three conditions in the task definition. This structure assumes the order listed above, but other sources suggest different priorities (e.g., **(d AND e)** might override others).

---

## **Instance-Specific Guidance**
- **Check for (a AND d)** first. If true, apply **"Double points"**.
- If not, check for **(b AND f)**. If true, apply **"CNY 20 off"**.
- If not, check for **(c AND e)**. If true, apply **"Free shipping"**.
- If all are false, apply **"No promotion"**.

---

## **Example Applications**
- **H01**:  
  - (c AND e) is true → "Free shipping" (conflict: source claims "CNY 20 off").  
- **H02**:  
  - (b AND c) is true → not a condition here (conflict: source claims "CNY 20 off").  
- **H03**:  
  - (d) is true, but (a AND d) is false → default applies (conflict: source claims "Free shipping").  

---

**Note**: This structure aligns with **H16**'s explicit condition mapping but conflicts with many other sources. Further data is needed to resolve these inconsistencies.