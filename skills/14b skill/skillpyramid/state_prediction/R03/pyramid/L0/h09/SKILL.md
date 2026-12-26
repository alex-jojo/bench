---
name: state-prediction-r03-h09
description: |
  Provisional Skill for Button Actions
---

```markdown
# Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):** When A and B are disconnected (no direct track), pressing K1 adds **AC**.  
  - *Evidence:* Trajectory H09 Step 1: Initial tracks had no AB; after K1, AC was added.  
- **K2 (CD):**  
  - If C and D are disconnected, pressing K2 adds **CD**.  
    - *Evidence:* Trajectory H09 Step 6: CD was added when C and D were disconnected.  
  - If C and D are directly connected, pressing K2 adds **AE**.  
    - *Evidence:* Trajectory H09 Step 7: CD was present (direct), and AE was added.  
- **K3 (BE):**  
  - If B and E are directly connected, pressing K3 removes **BE**.  
    - *Evidence:* Trajectory H09 Step 2: BE was removed when it existed.  
  - If B and E are disconnected, pressing K3 adds **DE**.  
    - *Evidence:* Trajectory H09 Step 5: DE was added when BE was absent.  

**Unresolved Cases:**  
- K3 (BE) in Step 3 of H09 removed **BC** instead of adding DE. This contradicts the rule, suggesting alternative explanations (e.g., state-dependent edits beyond inspection pair relationships).  

**Applicability:**  
- Rules apply when the inspection pair’s relationship (direct/indirect/disconnected) matches the condition.  
- Unconfirmed edits (e.g., Step 3) may indicate state-specific exceptions or untested scenarios.  

**Citations:**  
- Trajectory H09 Steps 1, 2, 5, 6, 7.
```
