---
name: state-prediction-r08-h13
description: |
  Skill: Button Actions Based on Inspection Pair Relationships
---

### Skill: Button Actions Based on Inspection Pair Relationships

**Supported Rules:**
- **K1 (AB):**  
  - *When the relationship between A and B is indirect* (connected via other stations, no direct track), **add AB**.  
  - *Evidence:* Trajectory H13 Step 1 (before: indirect, after: AB added).

- **K2 (CD):**  
  - *When the relationship between C and D is indirect* (connected via other stations, no direct track), **remove BC**.  
  - *When the relationship between C and D is disconnected* (no path between C and D), **add DE**.  
  - *When the relationship between C and D is direct* (direct track CD exists), **add AC**.  
  - *Evidence:*  
    - Step 2 (indirect → BC removed).  
    - Step 5 (disconnected → DE added).  
    - Step 7 (direct → AC added).

- **K3 (BE):**  
  - *When the relationship between B and E is direct* (direct track BE exists), **remove BE**.  
  - *When the relationship between B and E is disconnected* (no path between B and E), **remove AD**.  
  - *When the relationship between B and E is indirect* (connected via other stations, no direct track), **add CD**.  
  - *Evidence:*  
    - Step 3 (direct → BE removed).  
    - Step 4 (disconnected → AD removed).  
    - Step 6 (indirect → CD added).

**Unresolved Cases:**  
- No evidence for K1 when the relationship is direct or disconnected.  
- No evidence for K2 or K3 in other relationship states (e.g., K2 with indirect relationship but different tracks removed).  
- The rules are **provisional** and apply only to the observed scenarios in H13.  

**Action Applicability:**  
- Use the above rules to predict edits based on the inspection pair’s relationship **before** the button press.  
- Apply edits **only** to the target tracks specified by the rules.  

**Trajectory Cited:** H13.
