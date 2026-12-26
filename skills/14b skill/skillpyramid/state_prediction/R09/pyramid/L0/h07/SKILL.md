---
name: state-prediction-r09-h07
description: |
  Provisional Skill for Instance H07
---

### Provisional Skill for Instance H07

**Supported Rules:**

1. **K2 (CD) - Direct Relationship:**  
   - If the relationship between **C** and **D** is **direct** (track **CD** exists), pressing **K2** removes **CD**.  
   - *Evidence:* Step 3 (before: CD exists → after: CD removed).  

2. **K2 (CD) - Disconnected Relationship:**  
   - If the relationship between **C** and **D** is **disconnected** (no track **CD**), pressing **K2** adds **AC**.  
   - *Evidence:* Step 4 (before: no CD → after: AC added).  

3. **K1 (AB) - Indirect Relationship:**  
   - If the relationship between **A** and **B** is **indirect** (no direct track **AB**), pressing **K1** may **add AB** (e.g., Step 5) or **remove a track** (e.g., Step 2).  
   - *Unresolved:* Inconsistent effects (add vs. remove) when the relationship is indirect.  

4. **K3 (BE) - Direct Relationship:**  
   - If the relationship between **B** and **E** is **direct** (track **BE** exists), pressing **K3** removes **BC** or **DE** (e.g., Step 6 or 8).  
   - *Unresolved:* No consistent target track for removal.  

**Unresolved Cases:**  
- **K1 (AB):** Inconsistent behavior when the relationship is indirect (adds AB in Step 5, removes AE in Step 2).  
- **K3 (BE):** No clear rule for indirect relationships (removes AD in Step 1, but no pattern for direct relationships).  
- **K2 (CD):** Adding **AC** when the relationship is disconnected (Step 4) is not directly tied to the inspection pair **CD**, suggesting potential contextual dependencies or exceptions.  

**Applicability:**  
- Rules for **K2** are partially supported but require further validation.  
- **K1** and **K3** effects are inconsistent and may depend on unobserved factors (e.g., other tracks or global goals).  

**Trajectory ID:** H07  
**Observations:**  
- Pressing **K2** when **C-D** is disconnected adds **AC** (Step 4).  
- Pressing **K2** when **C-D** is direct removes **CD** (Step 3).  
- Pressing **K1** when **A-B** is indirect may add **AB** or remove unrelated tracks (Steps 2 and 5).  

**Unconfirmed Possibilities:**  
- **K1** might toggle **AB** when the relationship is indirect, but this is not conclusively supported.  
- **K3** could target tracks connected to **B** or **E** when the relationship is direct, but this remains speculative.
