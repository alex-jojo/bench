---
name: state-prediction-r11-h20
description: |
  Provisional Skill: Button Effects and Relationships
---

### Provisional Skill: Button Effects and Relationships

**Observed Rules:**
1. **K2 (CD):**  
   - *If the relationship between C and D is **indirect** (connected via other stations), pressing K2 **adds** CD.*  
     - Example: Trajectory H20 Step 1 (before: CD absent, indirect connection via B).  
   - *If the relationship is **direct** (CD present), pressing K2 **removes** CD.*  
     - Example: Trajectory H20 Step 4 (before: CD present, direct track).  

2. **K3 (BE):**  
   - *If the relationship between B and E is **disconnected**, pressing K3 **adds** BE.*  
     - Example: Trajectory H20 Step 3 (before: BE absent, no connection between B and E).  

3. **K1 (AB):**  
   - *If the relationship between A and B is **direct** (AB present), pressing K1 **removes** AB.*  
     - Example: Trajectory H20 Step 2 (before: AB present).  
   - *If the relationship is **disconnected** (no connection between A and B), pressing K1 **adds** AB.*  
     - Example: Trajectory H20 Step 3 (before: AB absent, but this step involves K3).  
     - **Conflict noted:** Step 5 (before: AB absent, disconnected) shows K1 removing CD instead of adding AB. This contradicts the inferred rule and remains **untested** or **evidence of an exception**.

**Unresolved Case:**  
- Trajectory H20 Step 5: K1 (AB) pressed when A-B is disconnected. Expected: Add AB. Observed: CD removed. This contradicts the inferred rule for K1. **No evidence** supports this alternative behavior; it may be a data anomaly or require further testing.

**Conclusion:**  
- Rules for **K2** and **K3** are consistent with observed steps.  
- **K1**'s behavior is partially supported but has an unresolved contradiction in Step 5.  
- Future tasks should test K1's action when A-B is disconnected to confirm or refute the rule.
