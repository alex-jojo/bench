

**Skill:**  
Evaluate the three conditions in order:  
1. **First Condition**: If the customer is a first-time order (a) **OR** placed via the app (c), apply **"Double points"**.  
2. **Second Condition**: If the customer is a member (b) **OR** the subtotal meets CNY 200 (d), apply **"CNY 20 off"**.  
3. **Third Condition**: If the order includes a store-brand item (e) **OR** placed on a weekend (f), apply **"Free shipping"**.  
4. **Default**: If all conditions are false, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Priority Order**: Conditions are evaluated in the listed sequence. For example, if a first-time order (a) and a weekend (f) are true, "Double points" overrides "Free shipping" due to condition priority.  
- **Unresolved Conflicts**:  
  - Condition 1 (a/c) may map to "Double points" or "Free shipping" depending on instance-specific logic (e.g., H02 vs. H06).  
  - Condition 2 (b/d) consistently maps to "CNY 20 off" across most sources.  
  - Condition 3 (e/f) may map to "Free shipping" or "Double points" in ambiguous cases (e.g., H12 vs. H18).  
- **Key Exceptions**: Ensure the first true condition is prioritized, even if it conflicts with other facts (e.g., a true overrides d true).  

**Example**:  
- If a = true (first order) and c = false, "Double points" applies.  
- If a = false, b = true, and d = false, "CNY 20 off" applies.  
- If e = true and f = true, "Free shipping" applies (unless overridden by a higher-priority condition).  
- If all conditions are false, "No promotion" is the default.  

**Note**: Conflicts between condition mappings (e.g., c triggering "Free shipping" in H02 vs. "Double points" in H06) remain unresolved without explicit condition-promotion rules. Prioritize the listed order to ensure consistency.