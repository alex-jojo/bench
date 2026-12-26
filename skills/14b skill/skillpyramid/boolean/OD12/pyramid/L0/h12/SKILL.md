---
name: OD-od12-h12
description: |
  **Skill:**
---

**Skill:**  
Check for the following conditions in order:  
1. **First order (a) AND membership is "Member" (b)** → Apply "Double points" if true.  
2. **Order via app (c) AND subtotal ≥ CNY 200 (d)** → Apply "CNY 20 off" if true.  
3. **Includes store-brand item (e) AND placed on weekend (f)** → Apply "Free shipping" if true.  

**Observations from H12:**  
- a is **true** (first order), but b is **false** (membership is "Regular customer"), so condition 1 fails.  
- c and d are **false** (website, subtotal < 200), so condition 2 fails.  
- e is **true** (store-brand item), but f is **false** (Wednesday), so condition 3 fails.  
- **Default "No promotion"** applies.  

**Unresolved Alternatives:**  
- The mapping of conditions to labels ("Double points," etc.) is not explicitly confirmed here.  
- No evidence yet rules out other possible condition-label mappings.  

**Instance-Specific Guidance:**  
Prioritize checking the three conditions in sequence. If all fail, default to "No promotion."
