

### Skill: Toggle Inspection Pair Track Based on Connection Status

**Rules:**
- **Action:** Pressing a button toggles the track between its assigned inspection pair.
  - **If the inspection pair is disconnected (no direct or indirect path):** Add the track between them.
  - **If the inspection pair is directly connected (track exists):** Remove the track between them.
  - **If the inspection pair is indirectly connected (connected through other stations):** No change to the inspection pair's track (but other tracks may be affected based on context).

**Applicability:**
- This rule applies to all buttons (K1, K2, K3) and their respective inspection pairs (AB, CD, BE).
- Confirmed by trajectories like:
  - **H02:** K1 adds AB when AB is disconnected.
  - **H01:** K3 adds BE when BE is disconnected.
  - **H09:** K2 removes CD when CD is directly connected.

**Unresolved Cases:**
- Exceptions like **H01** (K3 removes AD instead of adding BE) and **H06** (K3 removes AD instead of adding BE) suggest potential variations or additional rules not captured here. These may depend on other factors (e.g., track redundancy, budget constraints) not explicitly modeled in the rule.

**Citations:**
- **H01, H02, H08, H09, H11, H17:** Support the toggle rule for disconnected/connected inspection pairs.
- **H06, H01:** Highlight possible exceptions requiring further analysis.