---
name: state-prediction-r10-h13
description: |
  Skill: Button Press Effects and Relationship Classification
---

### Skill: Button Press Effects and Relationship Classification

**Observed Rules:**
- **K2 (CD) adds BC** when the relationship between **C and D** is **indirect** (connected via other stations).
- **K3 (BE) adds BE** when the relationship between **B and E** is **disconnected** (no route exists).
- **K3 (BE) removes BE** when the relationship between **B and E** is **direct** (track BE exists).

**Applicability:**
- These rules are supported by trajectory **H13**:
  - In **step 3**, before pressing K2 (CD), **C and D** are **indirectly connected** (via E). Pressing K2 adds **BC**, not CD (conflict with inspection pair, but observed effect).
  - In **step 2**, before pressing K3 (BE), **B and E** are **disconnected** (no direct or indirect route). Pressing K3 adds **BE**.
  - In **step 4**, before pressing K3 (BE), **B and E** are **directly connected** (BE exists). Pressing K3 removes **BE**.

**Unresolved Cases:**
- **K2 (CD)** inconsistently affects tracks other than CD (e.g., step 1 removes DE, step 3 adds BC). The inspection pair’s track (CD) is not always modified, suggesting the button may affect other tracks under certain conditions.
- **K1 (AB)** is untested in this trajectory, so its effect remains unknown.

**Conclusion:**
- Pressing **K3 (BE)** toggles **BE** based on the **B-E relationship** (add if disconnected, remove if direct).
- **K2 (CD)** shows ambiguous behavior, but adding **BC** when **C-D** is indirect is observed. Further testing is needed to confirm its relationship to the inspection pair.
