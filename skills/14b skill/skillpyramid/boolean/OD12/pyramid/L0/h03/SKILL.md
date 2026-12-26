---
name: OD-od12-h03
description: |
  **Skill for Instance H03**
---

**Skill for Instance H03**  
- **Observations**:  
  - Conditions (b: Member, c: App, d: ≥CNY200) are all true.  
  - Conditions (e: store-brand, f: weekend) are also true.  
  - The submitted label "Free shipping" was incorrect, confirming that the first applicable condition (not the second) determines the promotion.  

- **Provisional Rule**:  
  If **(Member AND App AND subtotal ≥ CNY200)** is true, apply **"CNY 20 off"** (Condition 1). This takes precedence over later conditions, even if they are also true.  

- **Unresolved Alternatives**:  
  The exact structure of the three conditions is unknown, but Condition 1 likely prioritizes membership, app usage, and subtotal. Other combinations (e.g., store-brand + weekend) may map to "Free shipping" but are evaluated **after** Condition 1.  

- **Instance-Specific Guidance**:  
  Always check if **Condition 1 (b ∧ c ∧ d)** is true first. If so, select **"CNY 20 off"** regardless of other true conditions.  

**Supporting Trajectory ID**: H03 (incorrect submission of "Free shipping" confirms Condition 1 override).
