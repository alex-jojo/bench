---
name: state-prediction-r11-h11
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules:**

- **K1 (AB):**
  - If **direct** (track AB exists), pressing K1 **removes AB**.  
    *Evidence:* Step 3 (H11) removed AB when AB was present.

- **K2 (CD):**
  - If **disconnected** (no path between C and D), pressing K2 **adds DE**.  
    *Evidence:* Step 1 (H11) added DE when C and D were disconnected.
  - If **indirect** (C and D connected via E), pressing K2 **adds CD**.  
    *Evidence:* Step 2 (H11) added CD when C and D were indirectly connected.

- **K3 (BE):**
  - If **indirect** (B and E connected via C), pressing K3 **removes CE**.  
    *Evidence:* Step 4 (H11) removed CE when B and E were indirectly connected.
  - If **direct** (track BE exists), pressing K3 **adds AC**.  
    *Evidence:* Step 6 (H11) added AC when BE was present.

**Unresolved Cases:**
- **K3 (BE):** The rule for **direct** (BE exists) adds AC, but the rationale for targeting AC is unclear. This could be a unique edge case or an untested possibility.  
- **K2 (CD):** The edit (DE/CD) depends on the relationship, but the logic for selecting DE over CD when disconnected is not fully explained.

**Applicability:**
- These rules apply to the observed trajectory (H11) and are derived from the changes in track sets.  
- Unresolved cases (e.g., K3's AC addition) may require further testing to confirm consistency.  

**Caveats:**
- A single trajectory does not prove universal rules; alternative explanations (e.g., arbitrary track edits) cannot be ruled out without additional data.
