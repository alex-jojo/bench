---
name: HT-ht01-h10
description: |
  **Provisional Skill for Instance H10**
---

**Provisional Skill for Instance H10**  
- **Observations**:  
  - **a** (meeting starts before 09:00 on the day after check-in) is **true** (08:20).  
  - **b** (intercity train arrival) is **true**.  
  - **c** (≥3 consecutive nights) is **true** (5 nights).  
  - **d** (arrival ≥22:00 on check-in date) is **true** (23:10).  
  - **e** (first visit to destination) is **false**.  
  - **f** (≥2 people) is **true** (2 people).  

- **Condition Evaluation**:  
  The three conditions (each using two facts) likely include:  
  1. **a AND e** → **False** (a is true, e is false).  
  2. **b AND d** → **True** (both true).  
  3. **c AND f** → **True** (both true).  

  Since **b AND d** is the first true condition, the hotel is determined by this rule. The submitted label "Yunbo Hotel" was incorrect, implying the correct mapping for **b AND d** is **Hechuan Hotel** (not Yunbo).  

- **Unresolved Alternative**:  
  If **c AND f** (also true) maps to a different hotel, it could override **b AND d** if the conditions are ordered differently. However, **b AND d** being first in evaluation takes precedence.  

- **Instance-Specific Guidance**:  
  When **b (intercity train)** and **d (arrival ≥22:00)** are true, select **Hechuan Hotel**. Avoid assuming the default unless all three conditions are false.  

**Correct Label**: `Hechuan Hotel`
