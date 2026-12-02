

**Skill**:  
Evaluate promotions in this order:  
1. **First order (a)**: If true, apply **"Double points"**.  
2. **Subtotal ≥ CNY 200 (d)**: If true, apply **"CNY 20 off"**.  
3. **Weekend order (f)**: If true, apply **"Free shipping"**.  
4. **Default**: If none of the above, apply **"No promotion"**.  

**Instance-Specific Guidance**:  
- **Priority**: Conditions are evaluated sequentially (a → d → f).  
- **Conflicts**: If multiple conditions are true (e.g., a and d), **a takes precedence** (as seen in H09, H10, H15).  
- **Unresolved**:  
  - If **d** triggers **"Free shipping"** (e.g., H05, H08) instead of **"CNY 20 off"**, the mapping depends on condition structure.  
  - **Store-brand items (e)** and **app usage (c)** are not explicitly tied to promotions in this framework but may influence other scenarios.  

**Label Mapping**:  
- **a** → "Double points"  
- **d** → "CNY 20 off"  
- **f** → "Free shipping"  
- Default → "No promotion"  

**Notes**: This skill prioritizes **a** over **d** and **f**, aligning with examples where first-order customers receive "Double points" despite meeting other conditions. However, ambiguity remains if **d** or **f** are evaluated first in alternative condition structures.