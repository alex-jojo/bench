---
name: state-prediction-r04-h03
description: |
  Provisional Skill for Instance H03
---

### Provisional Skill for Instance H03

**Supported Rules:**
- **K3 (BE)**: When the inspection pair **BE** has a **direct** relationship (track exists), pressing **K3** removes **BE**.  
  *Evidence*: Step 1 of H03 (before: BE exists; after: BE removed).

**Unresolved Cases:**
- **K3 (BE)**: When the inspection pair **BE** has an **indirect** relationship (no direct track, but connected via other stations), the edit is **add** (e.g., AC in Step 2, DE in Step 4). However, the target track is not consistently the inspection pair (BE) or predictable from the relationship.  
  *Observation*: Step 2 (added AC), Step 4 (added DE) — no clear pattern.

- **K2 (CD)** and **K1 (AB)**: When the inspection pair has an **indirect** relationship, the edit varies (e.g., K2 removes BD in Step 3; K1 removes DE in Step 5). No consistent rule is supported by the single example.

**Applicability:**
- The **direct → remove** rule for K3 is confirmed. Other cases require further evidence to generalize.

**Unresolved Possibilities:**
- The edit for indirect relationships may depend on other factors (e.g., track density, proximity to the inspection pair). Current data does not rule out alternative explanations for K2/K1 behavior.
