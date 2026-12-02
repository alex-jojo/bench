

# Skill for Future Cases

## Decision Procedure

Evaluate the following conditions in order. If a condition is met, apply the corresponding promotion. If none apply, use the default "No promotion".

---

### **Condition 1: a AND b AND c**  
- **Promotion:** "Double points"  
- **Facts used:** a (first order), b (Member), c (app)  
- **Rationale:** Confirmed in H01, H07, H16, and H18. When all three are true, "Double points" applies. If any is false, this condition is skipped.

---

### **Condition 2: d AND e**  
- **Promotion:** "CNY 20 off"  
- **Facts used:** d (subtotal ≥ CNY 200), e (store-brand item)  
- **Rationale:** Supported in H08, H13, H15, H17, H20. When both are true, "CNY 20 off" applies. Overrides "Free shipping" in H20 and other cases.

---

### **Condition 3: e AND f**  
- **Promotion:** "Free shipping"  
- **Facts used:** e (store-brand item), f (weekend order)  
- **Rationale:** Confirmed in H05, H10, H11, H19. When both are true, "Free shipping" applies. Overrides "CNY 20 off" if both conditions are met (e.g., H20).

---

## Unresolved Alternatives

1. **Membership Status (b):**  
   - H18 indicates "Regular customer" (non-member) blocks promotions even if other conditions are met. This may override the default logic.  
   - **Conflict:** If b is false, does it block all promotions (e.g., H18)? Or only specific ones? Unclear without explicit rules.

2. **Condition Precedence:**  
   - H17 shows "CNY 20 off" (d) takes precedence over weekend-based promotions (f).  
   - H20 shows "CNY 20 off" (d AND e) overrides "Free shipping" (e AND f).  
   - **Conflict:** Is "CNY 20 off" prioritized over "Free shipping" in all cases, or only when both conditions are met? Requires further validation.

3. **Order Channel (c):**  
   - H12 links b AND c to "CNY 20 off", but this would conflict with Condition 2 (d AND e).  
   - **Conflict:** Does c (app) contribute to "CNY 20 off" independently of d and e? Or is it only relevant in Condition 1? Unclear.

---

## Instance-Specific Guidance

- **Prioritize Condition 1 (a AND b AND c) first** for "Double points".  
- **If false, evaluate Condition 2 (d AND e)** for "CNY 20 off".  
- **If false, check Condition 3 (e AND f)** for "Free shipping".  
- **Default to "No promotion"** if all conditions fail.  

**Note:** If membership status (b) is "Regular customer", consider it a blocking factor even if other conditions are met (as in H18). Verify this explicitly in future cases.