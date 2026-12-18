---
name: state-prediction-r12-h18
description: |
  Skill: Button Action Rules for Track Edits
---

### Skill: Button Action Rules for Track Edits

**Rules:**  
- **K1 (AB):**  
  - If the relationship between A and B is **disconnected**, pressing K1 **adds** the track **AB**.  
  - If the relationship is **direct** (AB exists), pressing K1 **removes** AB.  
  - If the relationship is **indirect** (connected via other stations), pressing K1 **adds** AB.  

- **K2 (CD):**  
  - If the relationship between C and D is **disconnected**, pressing K2 **adds** CD.  
  - If direct (CD exists), pressing K2 **removes** CD.  
  - If indirect, pressing K2 **adds** CD.  

- **K3 (BE):**  
  - If the relationship between B and E is **disconnected**, pressing K3 **adds** BE.  
  - If direct (BE exists), pressing K3 **removes** BE.  
  - If indirect, pressing K3 **adds** BE.  

**Applicability:**  
- The rules apply based on the **pre-press relationship** of the inspection pair.  
- The **same button and relationship** always select the **same edit** (add/remove the track between the pair).  

**Unresolved Cases:**  
- **K1 in Trajectory H18 Step 1:**  
  - Before pressing K1, A and B are **disconnected** (no direct or indirect route).  
  - The observed edit added **AE** instead of AB, contradicting the rule. This could indicate a **data inconsistency** or an **untested edge case** (e.g., the button might target a different track, or the inspection pair mapping is misaligned).  
  - However, the **subsequent steps** (e.g., pressing K1 again adds AB) suggest the rule holds for K1 in other contexts.  

**Observations from Trajectory H18:**  
- **Step 1 (K1):**  
  - Before: A and B are **disconnected**.  
  - After: AE is added (conflict with rule).  
- **Step 2 (K1):**  
  - Before: A and B are **disconnected** (no AB track).  
  - After: AB is added (aligns with rule).  
- **Step 3 (K3):**  
  - Before: B and E are **directly connected** (BE exists).  
  - After: BE is removed (aligns with rule).  
- **Step 4 (K1):**  
  - Before: A and B are **directly connected** (AB exists).  
  - After: AB is removed (aligns with rule).  
- **Step 5 (K3):**  
  - Before: B and E are **indirectly connected** (via D or C).  
  - After: BE is added (aligns with rule).  

**Conclusion:**  
The rules hold for K1, K2, and K3 in most cases, but **K1 in Step 1** exhibits an inconsistency. This may reflect a **data error** or an **untested scenario** (e.g., the button might target a different track when the inspection pair is not the direct route). For future tasks, prioritize the **general rule** (add/remove the track between the inspection pair) and treat **Step 1** as an **exception** requiring further validation.
