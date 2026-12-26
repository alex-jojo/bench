---
name: state-prediction-p02-h14
description: |
  Skill: State-Transition Rules for Glyphs in Instance P02
---

### Skill: State-Transition Rules for Glyphs in Instance P02

#### **Glyph g1**
**Observed Behavior**:  
- When a **g1** button is clicked **and its original value is 0**, it **flips to 1**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 3: Clicking **H** (g1, original value 0) → flips to 1.  
  - Step 4: Clicking **F** (g1, original value 0) → flips to 1.  
  - Step 5: Clicking **A** (g1, original value 0) → flips to 1.  
- **Unconfirmed Cases**:  
  - Effects of clicking a **g1** button with original value **1** (no data in this trajectory).  

**Application Procedure**:  
- If a **g1** button is clicked and its value is **0**, flip it to **1**.  
- If its value is **1**, the effect is **unknown** (requires further observation).

---

#### **Glyph g2**
**Observed Behavior**:  
- When a **g2** button is clicked **and its original value is 1**, it **flips to 0**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 2: Clicking **E** (g2, original value 1) → flips to 0.  
- **Unconfirmed Cases**:  
  - Effects of clicking a **g2** button with original value **0** (no data in this trajectory).  

**Application Procedure**:  
- If a **g2** button is clicked and its value is **1**, flip it to **0**.  
- If its value is **0**, the effect is **unknown** (requires further observation).

---

#### **Glyph g3**
**Observed Behavior**:  
- When a **g3** button is clicked **and its original value is 1**, it **flips to 0**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 1: Clicking **I** (g3, original value 1) → flips to 0.  
- **Unconfirmed Cases**:  
  - Effects of clicking a **g3** button with original value **0** (no data in this trajectory).  

**Application Procedure**:  
- If a **g3** button is clicked and its value is **1**, flip it to **0**.  
- If its value is **0**, the effect is **unknown** (requires further observation).

---

### **Unresolved Cases**  
- The rules for **g1, g2, and g3** when clicked on **0** (for g2/g3) or **1** (for g1) are **not confirmed** by this trajectory.  
- No evidence of neighbor interactions for any glyph in this data.  
- The rules are **glyph-specific** and **value-dependent** (0 or 1) based on the observed transitions.  

**Note**: This skill is **provisional** and applies only to the observed conditions. Further testing is required to confirm rules for unobserved cases.
