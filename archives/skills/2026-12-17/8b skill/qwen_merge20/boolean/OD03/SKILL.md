

```markdown
## Combined Skill for Promotion Determination

**Priority Order of Conditions:**

1. **If the customer is a member (b) AND placed the order via the app (c):**  
   → **"Double points"**  
   *(Confirmed in H01, H12, H16. Overrides other conditions if met first.)*

2. **If the order is placed on Saturday or Sunday (f):**  
   → **"Free shipping"**  
   *(Confirmed in H02, H06, H11, H19. Applies if no higher-priority condition is met.)*

3. **If the subtotal is ≥ CNY 200 (d):**  
   → **"CNY 20 off"**  
   *(Confirmed in H08, H20. Applies if no higher-priority condition is met.)*

**Default (if none of the above conditions are met):**  
→ **"No promotion"**  
*(Confirmed in H03, H18. Applies when all three conditions fail.)*

---

**Instance-Specific Guidance:**  
- **Priority Conflicts:**  
  - If **a (first order)** is true but **b AND c** are false, "Double points" may still apply if **a** is part of a higher-priority condition (e.g., H14, H16).  
  - **Store-brand items (e)** or **d (subtotal)** may override lower-priority conditions if evaluated first (e.g., H15, H20).  

- **Unresolved Alternatives:**  
  - The exact condition order for **a (first order)**, **e (store-brand item)**, and **f (weekend)** remains unclear. For example:  
    - If **a** is prioritized over **f**, "Double points" could override "Free shipping".  
    - If **e** is prioritized over **d**, "Free shipping" might apply instead of "CNY 20 off".  

- **Key Exceptions:**  
  - **Membership (b)** and **app usage (c)** are critical for "Double points" but may not always trigger it (e.g., H07).  
  - **Weekend orders (f)** guarantee "Free shipping" only if no higher conditions are met (e.g., H02, H11).  

**Final Note:**  
Evaluate conditions in the stated priority order. If conflicts arise (e.g., **a** vs. **f**), further data is needed to resolve overrides. Default to "No promotion" only when all conditions fail.  
```