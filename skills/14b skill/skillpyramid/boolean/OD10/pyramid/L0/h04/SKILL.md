---
name: OD-od10-h04
description: |
  **Provisional Skill for Instance H04**
---

**Provisional Skill for Instance H04**  
When the customer has **zero prior orders** (`a`), placed the order via **App** (`c`), and includes a **store-brand item** (`e`), the promotion is **not** "CNY 20 off". The correct label in this case was **not** "CNY 20 off" (as per feedback), ruling out any condition mapping `a AND c AND e` to "CNY 20 off".  

**Unresolved Alternatives**:  
- The promotion could be "Double points" (if `a AND c AND e` triggers that rule).  
- Or "Free shipping" (if another condition using these facts applies).  
- Or "No promotion" (if none of the conditions apply, but this is unlikely given `a`, `c`, and `e` are true).  

**Supporting Trajectory ID**: H04 (submission "CNY 20 off" was incorrect).  

**Guidance for Future Cases**:  
If `a`, `c`, and `e` are all true, avoid selecting "CNY 20 off" as the promotion. Test whether "Double points" or "Free shipping" aligns with the conditions.
