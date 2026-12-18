---
name: state-prediction-r06-h06
description: |
  Skill: Button Action Effects and Relationship Classification with Reuse
---

### Skill: Button Action Effects and Relationship Classification

**Rules:**
- **K1 (AB)**: Toggles the presence of the track AB.
- **K2 (CD)**: Toggles the presence of the track CD.
- **K3 (BE)**: Toggles the presence of the track BE.

**Applicability:**
- The same button and relationship always select the same edit (add/remove), but the action depends on the current state of the track.
- A **direct** relationship exists if the track is present; **indirect** if connected via other tracks; **disconnected** if no route exists.

**Observations:**
- **Trajectory H06** shows that pressing **K2 (CD)** in the first step removes track **AC**, not CD. This contradicts the inspection pair's mapping, suggesting the button press may target an unrelated track (e.g., a rule-based error or mislabeling). However, the inspection pair **CD** is explicitly tied to **K2**, so the edit should target **CD**.
- In the **initial state**, **CD** is absent. Pressing **K2** would **add CD**, but the step shows **AC** is removed instead. This implies the button press may have unintended side effects or the data contains inconsistencies.
- **K1 (AB)** in step 2 adds **CD** (not AB), further suggesting potential rule mismatches or data errors.

**Unresolved Cases:**
- The button press **K2 (CD)** in the first step removes **AC** instead of toggling **CD**, violating the expected behavior. This could indicate a mislabeled inspection pair or an unaccounted rule.
- The relationship classification for **CD** in the initial state is **disconnected** (no direct track), but the button press's effect on **AC** is unclear.

**Conclusion:**
The inspection pair **CD** (K2) is **disconnected** before the press. However, the button's effect on **CD** is ambiguous due to conflicting data. Future steps should validate whether the edit always targets the inspection pair's track or if additional rules govern the action.

[reuse skill: track-presence-connectivity-check | when: pre-press relationship classification | provides: direct/indirect/disconnected status]

## Workflow
1. **Classify Pre-Press Relationship**: Use [reuse skill: track-presence-connectivity-check | when: pre-press relationship classification | provides: direct/indirect/disconnected status] to determine the initial relationship between the inspection pair stations.
2. **Apply Button Action**: Toggle the presence of the track specified by the inspection pair (e.g., K2 toggles CD).
3. **Post-Press Analysis**: Re-evaluate connectivity using the same track-presence-connectivity-check skill to determine new relationships.

## Verification
- Confirm the pre-press classification matches the track-presence-connectivity-check output
- Validate that button actions correctly toggle track presence
- Ensure post-press analysis reflects updated connectivity states

## Constraints / Guardrails
- Only evaluates the inspection pair's relationship, not other tracks
- Assumes tracks are undirected (AB and BA are equivalent)
- Does not account for button press effects, only pre-press state
- Relies on accurate track presence data for correct classification

## Output
- "direct": Track exists between stations
- "indirect": No direct track, but connected via other tracks
- "disconnected": No track or path exists between stations
