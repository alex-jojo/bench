---
name: state-prediction-r01-h11
description: |
  Skill: Button Press Effects on Track Map with Shared Toggle Operation
---

### Skill: Button Press Effects on Track Map

**Observed Rules:**
- **K3 (BE)** primarily toggles **BE** (step 4 adds, step 6 removes), but step 1 shows an exception where **DE** is removed instead. This deviation may indicate secondary effects or untested scenarios.
- **K2 (CD)** and **K1 (AB)** show inconsistent behavior unrelated to their inspection pairs (e.g., K1 affects AE/CD, K2 affects BC/AD), suggesting additional factors influence their operation.

**Applicability:**
- The core mechanism for **K3 (BE)** aligns with the shared operation of toggling the direct track between its inspection pair. Exceptions (e.g., step 1) remain unresolved.
- **K2 (CD)** and **K1 (AB)** lack consistent behavior tied to their inspection pairs, requiring further data to define their rules.

**Workflow:**
1. [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]
2. For **K3 (BE)**, verify the toggle operation (step 4/6) but note step 1's deviation (removal of **DE** instead of **BE**).
3. For **K2 (CD)** and **K1 (AB)**, observe inconsistent effects (e.g., K1 affects AE/CD, K2 affects BC/AD) and flag as unresolved cases.

**Verification:**
- Confirm the shared toggle operation for **K3 (BE)** (BE added/removed as expected).
- Document discrepancies (e.g., K3 removing **DE** in step 1, K2/K1 affecting unrelated tracks) as exceptions requiring further analysis.

**Constraints / Guardrails:**
- The shared operation applies only to direct tracks between inspection pairs (AB, CD, BE).
- Exceptions (e.g., K3's step 1) are not covered by the shared skill and require additional rules.

**Unresolved Cases:**
- **K3 (BE)**'s removal of **DE** in step 1.
- **K2 (CD)** and **K1 (AB)**'s inconsistent effects unrelated to their inspection pairs.

**Conclusion:**  
The primary mechanism for **K3 (BE)** is the shared toggle operation, but exceptions and unresolved cases for **K2 (CD)** and **K1 (AB)** require further investigation.
