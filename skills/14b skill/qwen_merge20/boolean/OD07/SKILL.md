

# Merged Skill for Promotion Application

## **Decision Procedure**  
Evaluate conditions in the following order. If a condition is met, apply the corresponding promotion. If none are met, apply the default.  

### **Ordered Conditions**  
1. **Condition 1 (a ∧ d):**  
   - **Facts:** First order (a), subtotal ≥ CNY 200 (d).  
   - **Promotion:** **"Free shipping"** (per H20, H18).  

2. **Condition 2 (b ∧ c):**  
   - **Facts:** Membership (b), order via App (c).  
   - **Promotion:** **"Double points"** (per H12, H11) or **"CNY 20 off"** (per H09, H19).  
   - **Conflict:** H12 and H11 suggest "Double points," but H09 and H19 suggest "CNY 20 off."  

3. **Condition 3 (e ∧ f):**  
   - **Facts:** Store-brand item (e), weekend order (f).  
   - **Promotion:** **"CNY 20 off"** (per H04, H08, H16).  

### **Default (if all conditions fail):**  
- **Promotion:** **"No promotion"** (per H07, H10, H14).  
- **Conflict:** H17 contradicts this, suggesting "CNY 20 off" as default when all facts are false.  

---

## **Instance-Specific Guidance**  
- **Prioritize Condition 1 (a ∧ d):** If met, apply **"Free shipping"** immediately.  
- **For Condition 2 (b ∧ c):**  
  - If "Double points" applies (H11, H12), use it.  
  - If "CNY 20 off" applies (H09, H19), use it.  
  - **Unresolved:** No clear precedence between these two promotions.  
- **For Condition 3 (e ∧ f):** Apply **"CNY 20 off"** (H04, H08, H16).  
- **Default:** Use **"No promotion"** unless H17's rule (CNY 20 off) is confirmed.  

---

## **Unresolved Conflicts**  
1. **Condition 2 (b ∧ c):**  
   - **"Double points"** vs. **"CNY 20 off"** (H11/H12 vs. H09/H19).  
2. **Default Promotion:**  
   - **"No promotion"** (H07, H10) vs. **"CNY 20 off"** (H17).  

---

## **Key Exceptions**  
- **H01 (a ∧ b ∧ c → "CNY 20 off"):** Not aligned with the above structure.  
- **H13 (b ∧ f → promotion):** Not resolved; could map to "Double points" or "CNY 20 off."  
- **H15 (b alone → "Free shipping"):** Contradicts H20's Condition 1 (a ∧ d → "Free shipping").  

---

## **Final Notes**  
- The structured conditions (a ∧ d, b ∧ c, e ∧ f) are supported by H20 and H18 but conflict with other sources.  
- Use **H20's precedence** unless evidence from H01, H13, or H15 overrides it.  
- **Default "No promotion"** is safest unless H17's rule is validated.