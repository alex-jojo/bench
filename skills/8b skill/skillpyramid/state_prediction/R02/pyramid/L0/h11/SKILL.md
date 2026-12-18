---
name: state-prediction-r02-h11
description: |
  Skill: Button Press Effects Based on Pre-Press Relationships
---

### Skill: Button Press Effects Based on Pre-Press Relationships

**Supported Rules:**
- **K1 (AB):** Toggles the AB track. If AB is absent, pressing K1 adds it; if present, it removes it.
- **K2 (CD):** Toggles the CD track. If CD is absent, pressing K2 adds it; if present, it removes it.
- **K3 (BE):** Adds the DE track when the pre-press relationship between BE is **indirect** (i.e., no direct track exists, but stations are connected via other tracks). If BE is absent, pressing K3 adds DE; if BE is present, it removes BE.

**Applicability:**
- **K1** and **K2** strictly toggle their respective inspection pair tracks (AB and CD). 
- **K3** deviates: it adds **DE** when the pre-press relationship between BE is **indirect** (as observed in the first step of trajectory H11). This suggests a non-direct mapping between the inspection pair (BE) and the track edited (DE), possibly due to an implicit rule tied to station connectivity.

**Unresolved Cases:**
- **K3**'s behavior may depend on additional contextual factors (e.g., station degrees or path lengths) not explicitly stated. For example, in trajectory H11, pressing K3 added DE when BE was indirectly connected, but it could also remove BE if the relationship were **disconnected** (no route exists). Further evidence is needed to confirm this pattern.

**Observations:**
- In trajectory H11, the first step (pressing K3) added **DE** when BE was **indirectly** connected (via A-D-C-E). This aligns with the rule that K3 adds DE under indirect BE relationships.
- Other steps (e.g., K2 toggling CD) follow the expected toggle behavior, confirming K1 and K2's rules.

**Citations:**
- Trajectory H11: Step 1 (K3 adds DE when BE is indirect), Step 2 (K2 removes CD), Step 3 (K2 adds CD), Step 4 (K3 adds BE), Step 5 (K1 adds CD).
