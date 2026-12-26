# Predict Track Toggle After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after pressing a button assigned to a station pair.

## Possible Strategies
1. Analyze current track connections for the inspection pair (CD).
2. Classify relationship state (direct/indirect/disconnected).
3. Apply button action based on retrieved skill patterns:
   - If direct (CD track present): Remove CD.
   - If disconnected (no connection between C and D): Add a track connecting C or D to another station.
   - If indirect (C and D connected via other stations): Toggle CD track (add if absent).

## Retrieved Lessons
- **state-prediction-r10-h19** suggests that when the inspection pair is disconnected, the button adds a track connecting one station in the pair to another. However, this applies only when there is no connection at all.
- **state-prediction-r10-h12** and **state-prediction-r10-h17** consistently show that buttons toggle the track between their assigned pair (e.g., K2 toggles CD).

## Execution Checklist
1. **Classify CD relationship state:**
   - Current tracks: AB, AC, AD, AE, BC, BD, CE, DE.
   - C is connected to B, E.
   - D is connected to B, E.
   - C and D are connected via B (C-B-D) or E (C-E-D).
   - **Conclusion:** CD is *indirect* (connected via other stations).

2. **Apply button action for K2 (CD):**
   - Since CD is *indirect* (not direct but connected), and no explicit rule for indirect state in retrieved skills, default to the most consistent rule: **toggle CD track**.
   - CD is absent in the current tracks → **add CD**.

3. **Update track map:**
   - Add CD to the existing tracks.
   - Final tracks: AB, AC, AD, AE, BC, BD, CE, DE, CD.

## Cautions
- Button behavior depends on the pair's relationship state, which may change dynamically.
- Do not assume consistent toggle behavior across different states without explicit rules.
- If CD were disconnected (no connection), the skill would add a track connecting C or D to another station, but this case is *indirect*, not disconnected.

Current observations and environment feedback always override this skill.