---
name: state-prediction-r10-h04
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Button K1 (AB):**
- **If the inspection pair AB is disconnected** (no direct track, no path), **add AB** (observed in step H04-3).
- **If AB is direct** (track exists), **remove AE** (observed in step H04-6).

**Button K2 (CD):**
- **If CD is direct** (track exists), **remove CD** (observed in step H04-1).
- **If CD is disconnected** (no track, no path), **add BC** (observed in step H04-7).

**Button K3 (BE):**
- **If BE is disconnected** (no track, no path), **add BE** (observed in step H04-4).
- **If BE is direct** (track exists), **add AC** (observed in step H04-5).

---

### Evidence and Uncertainties

- **K1 (AB)**: Confirmed rules for both disconnected (add AB) and direct (remove AE) relationships. Supported by steps H04-3 and H04-6.
- **K2 (CD)**: Confirmed rules for direct (remove CD) and disconnected (add BC) relationships. Supported by steps H04-1 and H04-7.
- **K3 (BE)**: Rule for disconnected (add BE) is confirmed in step H04-4. Rule for direct (add AC) is confirmed in step H04-5. However, step H04-2 shows an unexplained removal of AD when BE is disconnected, which **conflicts** with the inferred rule. This may indicate an untested possibility or an error in the trajectory.

---

### Unresolved Cases

- **K3 (BE)**: The removal of AD in step H04-2 (when BE is disconnected) contradicts the inferred rule of adding BE. This case remains unexplained and untested by other steps.
- **K3 (BE)**: No evidence for what happens if BE is indirect (connected via other stations). This scenario is not observed in the trajectory.

---

### Summary

The skill applies the above rules based on observed relationships and edits. Conflicts (e.g., step H04-2) suggest the need for further testing to confirm or revise the rules.
