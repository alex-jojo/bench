---
name: state-prediction-r08-h18
description: |
  Skill: Toggle the track between the assigned pair with reuse reference
---

### Skill: Toggle the track between the assigned pair

**Observations from trajectory H18:**
- **K1 (AB):** Pressing K1 added AB (step 6) and removed AB (step 7). This suggests toggling the AB track.
- **K2 (CD):** Pressing K2 added CD (step 8), and earlier steps removed BC (step 3) and added DE (step 4). This is inconsistent, but the final goal included CD, which was added via K3 in step 8 (possibly a misclassification).
- **K3 (BE):** Pressing K3 removed BE (step 1), AD (step 2), BD (step 7), and added CD (step 8). This is inconsistent, but the removal of BE (not in the goal) and eventual addition of CD (in the goal) suggest indirect effects.

**Supported Rules:**
- **K1 (AB):** [reuse skill: button-toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track based on connectivity]
- **K3 (BE):** [reuse skill: button-toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track based on connectivity]

**Unresolved Cases:**
- **K2 (CD):** Pressing K2 in step 3 removed BC (not CD), and in step 4 added DE (not CD). This contradicts the expected toggle of CD. No evidence confirms K2 toggles CD directly.
- **K3 (BE):** The addition of CD (step 8) is unexplained and may be a side effect or misclassification.

**Conclusion:**  
The core rule of toggling the inspection pair's track based on pre-press connectivity is now delegated to [reuse skill: button-toggle-inspection-pair-track]. However, K2 and K3 show inconsistent behavior, with K2 failing to toggle CD and K3 adding unrelated tracks (CD) when BE is absent. These cases remain untested and require further validation.
