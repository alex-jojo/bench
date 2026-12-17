

### Skill: Button Press Effect and Relationship Classification

**Rules:**
1. **Button Action:** Pressing a button toggles the track between its assigned stations (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).
2. **Relationship Classification:**
   - **Direct:** The inspection pair's track exists directly.
   - **Indirect:** No direct track, but a path exists through other stations.
   - **Disconnected:** No direct or indirect path exists between the inspection pair.

**Applicability:**
- Use this rule to determine the effect of a button press and classify the relationship of the inspection pair before the press.
- **Unresolved Cases:** If the current state has ambiguous connectivity (e.g., multiple paths), assume the relationship is **indirect** unless a direct track exists.

**Examples from Trajectories:**
- **H02 (K1: AB):** Initial tracks (AD, AE, BE, DE) → A and B are connected via AE-BE → **Indirect**.
- **H01 (K2: CD):** Initial tracks (AD, CD, CE) → CD exists → **Direct**.
- **H16 (K3: BE):** Initial tracks (BC, CD, CE) → BE not present, no indirect path → **Disconnected**.

**Reusability:**
- Apply this skill to any future instance by checking the current track set for the inspection pair's direct track or indirect connectivity.