---
name: state-prediction-r06-h12
description: |
  Skill: Button Effects and Relationship Classification with Track Analysis
---

### Skill: Button Effects and Relationship Classification

**Supported Rules:**
- **K1 (AB):** Toggles the presence of **AB**. If AB is disconnected, it adds AB; if direct, it removes AB.
- **K2 (CD):** Adds **BC** when CD is present. (Observed in step 3: CD was present, and BC was added.)
- **K3 (BE):** Removes **BE** if BE is present. (Observed in step 2: BE was present, and it was removed.)

**Applicability:**
- **K1**'s effect depends on the pre-press relationship of AB. For example:
  - In step 4, AB was disconnected → pressed K1 to add AB.
  - In step 5, AB was direct → pressed K1 to remove AB.
- **K2**'s effect is to add BC when CD is present (step 3). This may depend on CD's state, but the rule is not fully generalized.
- **K3**'s effect is to remove BE when BE is present (step 2). This is consistent.

**Unresolved Cases:**
- **K1's first step (H12):** Pressing K1 added **CD** instead of AB, contradicting the rule. This could indicate an edge case or an untested interaction (e.g., CD being prioritized when AB is disconnected). However, the evidence from later steps (steps 4–5) supports the rule for K1 toggling AB, suggesting this may be an anomaly or a misinterpretation of the trajectory.

**Observations:**
- The trajectory shows that **K1** toggles AB, **K3** removes BE, and **K2** adds BC. These rules align with the steps where the edits are clear (steps 2–5). The first step's CD addition remains unexplained but does not invalidate the other rules. 

**Conclusion:**
The skill is based on observed button effects, with **K1** toggling AB, **K3** removing BE, and **K2** adding BC. The first step's CD addition remains unexplained but does not invalidate the other rules.

[reuse skill: track-presence-connectivity-check | when: pre-press relationship check | provides: track presence and connectivity]
