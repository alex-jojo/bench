---
name: state-prediction-r12-h18
description: |
  Provisional Skill for Instance H18 with CD Track Toggle Reuse
---

### Provisional Skill for Instance H18

**Observed Rules:**
- **K1 (AB):**
  - **Disconnected AB:** Adds **AE** (observed in step 1, trajectory H18).
  - **Indirect AB:** Adds **AB** (observed in step 2, trajectory H18).
  - **Direct AB:** Removes **CD** (observed in step 4, trajectory H18).
- **K3 (BE):**
  - **Direct BE:** Adds **AD** (observed in step 3, trajectory H18).
  - **Disconnected BE:** Removes **CD** (observed in step 5, trajectory H18).
- **K2 (CD):**
  - [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

**Applicability:**
- These rules are derived from **trajectory H18**, where the same button and relationship consistently produced the same edit. The K2 rule now delegates to the `toggle-cd-track` skill for CD track management.

**Unresolved Cases:**
- The target tracks (e.g., **AE**, **AD**) edited by K1 and K3 are not explicitly determined by the inspection pair or their relationship status. This implies the rule may involve context beyond the inspection pair (e.g., other connected stations or map state).
- No evidence rules out alternative explanations (e.g., K1 removing a different track when AB is direct). The observed behavior is specific to trajectory H18 and may not generalize without further data.

**Example:**
- In step 1 (H18), pressing **K1** when **AB** is disconnected adds **AE**.
- In step 5 (H18), pressing **K3** when **BE** is disconnected removes **CD**.
