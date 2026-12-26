---
name: OD-od01-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
If the order includes a store-brand item **and** was placed on a weekend, apply **"CNY 20 off"**.  

- **Observations**:  
  - Fact **e** (store-brand item) and **f** (Saturday) are both **true** in this case.  
  - The submitted label **"CNY 20 off"** was confirmed correct, aligning with this rule.  
  - Other conditions (e.g., `a AND d` for "Double points") are **false** due to `d = 86 < 200`.  

- **Unresolved Alternatives**:  
  - The exact structure of the three conditions is inferred from this single example.  
  - Future cases must verify if other combinations (e.g., `a AND e` or `b AND c`) override this rule.  

- **Supporting Trajectory**:  
  - **H02**: Confirms `e AND f` → "CNY 20 off".  

**Guidance**: Prioritize checking for **store-brand items + weekend orders** first. If false, evaluate other conditions in sequence.
