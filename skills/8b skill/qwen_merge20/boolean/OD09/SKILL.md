

**Skill:**  
Evaluate conditions in this priority order:  
1. If **a** (first order) is true → **"Double points"**.  
2. Else if **b** (membership) is true → **"Double points"**.  
3. Else if **d** (subtotal ≥ CNY 200) is true → **"CNY 20 off"**.  
4. Else if **e** (store-brand item) is true → **"CNY 20 off"**.  
5. Else if **f** (Saturday/Sunday) is true → **"Free shipping"**.  
6. Else → **"No promotion"**.  

**Instance-Specific Guidance:**  
- **"Double points"** is prioritized for first-time orders (a) or members (b).  
- **"CNY 20 off"** applies if **d** (subtotal ≥200) or **e** (store-brand) is the first true condition.  
- **"Free shipping"** is only triggered if **f** (weekend) is the first true condition and no higher-priority conditions are met.  
- **"No promotion"** defaults if all three conditions are false.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., **e** vs. **d**) may vary in real-world scenarios, but this structure aligns with observed examples.  
- **"Free shipping"** could depend on additional criteria not explicitly tested (e.g., subtotal thresholds).  
- Overlaps between conditions (e.g., **c** [app] or **e** [store-brand] triggering **"Double points"**) require further validation.  

**Label Mapping:**  
- **"Double points"** ← a or b  
- **"CNY 20 off"** ← d or e  
- **"Free shipping"** ← f  
- **"No promotion"** ← all false