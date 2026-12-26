---
name: state-prediction-r03-h03
description: |
  Skill: Button Effects Based on Inspection Pair Relationships
---

### Skill: Button Effects Based on Inspection Pair Relationships

**Rules:**
- **K1 (AB):**
  - **Indirect** (A-B connected via E): Remove **BE**.
  - **Disconnected**: Add **AC**.
- **K2 (CD):**
  - **Indirect** (C-D connected via E): Add **CD**.
  - **Disconnected**: Remove **BD**.
- **K3 (BE):**
  - **Disconnected**: Add **DE**.

**Evidence:**
- **H03** confirms these rules:
  - Step 1: K1 removes BE (A-B indirect → remove BE).
  - Step 2: K2 removes BD (C-D disconnected → remove BD).
  - Step 3: K3 adds DE (B-E disconnected → add DE).
  - Step 4: K1 adds AC (A-B disconnected → add AC).
  - Step 5: K2 adds CD (C-D indirect → add CD).

**Unresolved Cases:**
- No evidence for K1 when A-B is **direct** (no such step in the trajectory).
- No evidence for K2 when C-D is **direct**.
- No evidence for K3 when B-E is **indirect**.

**Applicability:**
- Rules apply only to the relationships observed in the trajectory. Other scenarios (e.g., K1 on direct A-B) are untested.
