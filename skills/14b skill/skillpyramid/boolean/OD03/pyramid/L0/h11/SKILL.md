---
name: OD-od03-h11
description: |
  **Provisional Skill for Instance H11**
---

**Provisional Skill for Instance H11**  
If the order was placed on a Saturday or Sunday (f is true), apply **"Free shipping"**.  

**Observations:**  
- In this case, `f` (Saturday) is true, and the correct promotion was **"Free shipping"** (confirmed by feedback).  
- Other facts (a, b, c, d, e) are false, so no other conditions apply.  

**Unresolved Alternatives:**  
- The conditions for other promotions (e.g., "CNY 20 off" or "Double points") are not tested here, as their required facts are false.  
- The exact combination of facts used in the three conditions is not fully determined, but this instance confirms that `f` maps to **"Free shipping"**.  

**Future Guidance:**  
- Prioritize checking `f` (weekend order) for **"Free shipping"**.  
- If `f` is true, apply **"Free shipping"** unless another condition explicitly overrides it.  

**Supporting Trajectory ID:** H11
