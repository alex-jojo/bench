---
name: state-prediction-r02-h12
description: |
  Provisional Skill for Instance H12
---

### Provisional Skill for Instance H12

**Observed Effects:**
- **K2 (CD)**:  
  - In **step 1**, pressing K2 removes **AD** from a map that initially includes AD, AE, CE.  
  - In **step 2**, pressing K2 adds **BC** to a map with AE, CE.  
  - This suggests **K2 does not consistently toggle CD** (as per inspection_pairs), but instead **adds BC** in this context.  

- **K1 (AB)**:  
  - In **step 3**, pressing K1 adds **AB** to a map without it.  

- **K3 (BE)**:  
  - In **step 4**, pressing K3 adds **DE** to a map without it.  

**Supported Rules:**  
1. **K2 (CD)**:  
   - **Adds BC** when the current map has AE, CE (step 2).  
   - **Removes AD** when the current map has AD, AE, CE (step 1).  
   - This contradicts the inspection_pairs (K2 should affect CD), but the observed changes suggest **K2 modifies unrelated tracks** in this instance.  

2. **K1 (AB)**:  
   - **Adds AB** when it is absent.  

3. **K3 (BE)**:  
   - **Adds DE** when it is absent.  

**Unresolved Cases:**  
- The inspection_pairs (K2: CD) do not align with observed effects (removing AD, adding BC). This may indicate a **misalignment between button assignments and actual edits** in this instance, or a **context-dependent rule** (e.g., K2 adds BC when AE and CE are present).  

**Caveats:**  
- The skill is provisional and based on **single observations** (e.g., K2 adds BC in step 2). These cannot establish **always/never rules**.  
- **Failed reward (0)** indicates the goal was not reached within the budget, but individual steps (e.g., adding AB, BC, DE) were correct.  

**Summary:**  
- Press **K1** adds AB when absent.  
- Press **K3** adds DE when absent.  
- Press **K2** has **inconsistent effects** (removes AD, adds BC) that do not match its inspection pair (CD). Further data is needed to confirm whether this is a bug or a contextual rule.  

---  
**Trajectory IDs Referenced:** H12 (steps 1–4).
