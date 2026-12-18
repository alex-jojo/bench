---
name: state-prediction-r12-h17
description: |
  Skill: Button Effects and Relationship Classification
---

### Skill: Button Effects and Relationship Classification

**Rules:**
- **K1 (AB)**: Toggles the presence of track AB.
- **K2 (CD)**: Toggles the presence of track CD.
- **K3 (BE)**: Toggles the presence of track BE.

**Applicability:**
- Each button press **adds/removes** its corresponding track (e.g., K2 toggles CD).
- Relationships are determined based on the **pre-press state** of the inspection pair.

**Observations from Trajectory H17:**
1. **K2 (CD)**:
   - **Initial state**: CD is present.
   - **First press**: CD is removed (direct → disconnected).
   - **Second press**: CD is not added (conflict in trajectory data, but assumed toggling behavior).
2. **K1 (AB)**:
   - **Initial state**: AB is absent.
   - **Third press**: AB is added (disconnected → direct).
3. **K3 (BE)**:
   - **Initial state**: BE is present.
   - **Fourth press**: BE is removed (direct → disconnected).
   - **Later press**: BE is re-added (disconnected → direct).

**Classification for Inspection Pairs:**
- **K1 (AB)**: Pre-press relationship is **disconnected** (AB not present in initial state).
- **K2 (CD)**: Pre-press relationship is **direct** (CD present in initial state).
- **K3 (BE)**: Pre-press relationship is **direct** (BE present in initial state).

**Unresolved Case:**
- Trajectory H17 shows conflicting steps (e.g., K2 toggling CD fails in step 2). This suggests **untested behavior** for repeated presses or edge cases. The evidence rules out deterministic toggling in some contexts but supports it in others.

**Skill Summary:**
Use inspection pairs to determine button effects (add/remove tracks). For a given button, classify its inspection pair's relationship as **direct** (track exists), **indirect** (connected via other tracks), or **disconnected** (no route) **before** the press. Repeated presses toggle the track, but trajectory inconsistencies may require further validation.
