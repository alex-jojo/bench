---
name: state-prediction-r12-h06
description: |
  **Skill for K1, K2, K3 in Trajectory H06:**
---

**Skill for K1, K2, K3 in Trajectory H06:**

- **K1 (AB):**  
  - *If direct (AB exists)*: **Remove AB**.  
  - *Evidence*: Step 3 (before: AB present → after: AB removed).  
  - *Unresolved*: No data for indirect/disconnected relationships.

- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]
  - *Evidence*: Steps 1 (disconnected → add CD) and 4 (direct → remove CD).

- **K3 (BE):**  
  - *If direct (BE exists)*: **Add AD**.  
  - *If indirect (B-E connected via other stations)*: **Remove CE**.  
  - *If disconnected (no B-E connection)*: **Add BD**.  
  - *Evidence*:  
    - Step 2 (direct → add AD).  
    - Step 5 (indirect → remove CE).  
    - Step 6 (disconnected → add BD).  

**Unresolved Cases**:  
- K1’s effect when AB is indirect/disconnected.  
- K3’s effect for other relationship types (e.g., disconnected with different paths).  

**Note**: Rules apply only to the observed relationships in H06. Other scenarios are untested.
