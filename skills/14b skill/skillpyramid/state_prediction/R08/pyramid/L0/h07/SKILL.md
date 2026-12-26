---
name: state-prediction-r08-h07
description: |
  Skill for Trajectory H07
---

```markdown
### Skill for Trajectory H07

**Rules Derived from Observations:**

1. **K1 (AB):**  
   - **When relationship is direct** (AB exists):  
     Pressing K1 **removes AB**.  
     *Evidence:* Step 6 (before: AB exists; after: AB removed).

2. **K2 (CD):**  
   - **When relationship is indirect** (C-D connected via B):  
     Pressing K2 **removes BC**.  
     *Evidence:* Step 1 (before: C-D indirect; after: BC removed).  
   - **When relationship is disconnected** (C-D not connected):  
     Pressing K2 **adds DE**.  
     *Evidence:* Step 4 (before: C-D disconnected; after: DE added).

3. **K3 (BE):**  
   - **When relationship is direct** (BE exists):  
     Pressing K3 **removes BE**.  
     *Evidence:* Step 2 (before: BE exists; after: BE removed).  
   - **When relationship is indirect** (B-E connected via D):  
     Pressing K3 **adds CD**.  
     *Evidence:* Step 5 (before: B-E indirect; after: CD added).  
   - **When relationship is disconnected** (B-E not connected):  
     Pressing K3 **removes AD**.  
     *Evidence:* Step 3 (before: B-E disconnected; after: AD removed).

**Unresolved Cases:**  
- The rule for K2 when relationship is indirect (remove BC) and disconnected (add DE) is supported by one example each. Further data is needed to confirm consistency.  
- The rule for K3 when relationship is indirect (add CD) is untested in other states.  
- No evidence for K2 when relationship is direct (e.g., CD exists).  

**Applicability:**  
These rules apply to the observed trajectory and are provisional. They may not generalize to all states without further testing.
```
