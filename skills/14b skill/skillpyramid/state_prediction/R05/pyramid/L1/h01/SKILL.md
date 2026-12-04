---
name: state-prediction-r05-h01
description: |
  Skill: Button Press Effects Based on Station Relationships (using toggle-inspection-pair-track)
---

### Skill: Button Press Effects Based on Station Relationships

**Observed Rules:**
- **Direct Relationship (track exists):** Pressing the button removes the track between the assigned pair.  
  - *Example:* In `H01`, pressing **K2 (CD)** when CD is direct (present in `["AC","AD","AE","BC","CD"]`) removes CD.  

- **Disconnected Relationship (no route exists):** Pressing the button adds a track that connects the assigned pair via an intermediate station.  
  - *Example:* In `H01`, pressing **K3 (BE)** when BE is disconnected (no route between B and E) adds **CE**, connecting B → C → E.  

- **Indirect Relationship (connected via other stations):**  
  - *Inconsistent behavior observed:*  
    - Pressing **K1 (AB)** when AB is indirect (A connected to B via C) may either:  
      - **Add AB** (as in `H01` step 5, where AB is added after indirect connection).  
      - **Remove a track** on the indirect path (as in `H01` step 2, where AC is removed despite AB being the assigned pair).  
  - *Unresolved:* Whether the button removes a track on the indirect path or adds the direct track depends on context, but no definitive rule is established from this data.  

**Unresolved Cases:**  
- The effect of pressing a button when the assigned pair is **indirect** (e.g., `K1` in `H01` step 2) is ambiguous. The removal of AC (not AB) contradicts the expectation of toggling the assigned pair’s track. This may reflect an untested possibility or a rule not fully captured by the trajectory.  

**Applicability:**  
- Rules for **direct** and **disconnected** relationships are supported by `H01` steps 1, 4, and 5.  
- **Indirect** cases require further testing to confirm consistent behavior.  

**Trajectory Evidence:**  
- `H01` step 1: K2 (CD) removes CD (direct → removed).  
- `H01` step 4: K3 (BE) adds CE (disconnected → connected via C).  
- `H01` step 5: K1 (AB) adds AB (indirect → direct).  
- `H01` step 2: K1 (AB) removes AC (indirect → inconsistent).  

**Workflow:**  
[reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]  

**Conclusion:**  
This skill delegates track modification logic to `toggle-inspection-pair-track`, which handles direct → remove and disconnected/indirect → add/connect operations. However, inconsistent behavior in indirect cases (e.g., step 2) remains unresolved and requires further validation.

--- SKILL 2 ---
name: toggle-inspection-pair-track
description: Toggle track presence between inspection pair stations based on relationship state

# Toggle Inspection Pair Track

## Purpose
Toggle the presence of a track between two stations assigned to a button press, based on their current relationship state (direct/indirect/disconnected).

## When to Use
When a button press is made for an inspection pair (AB/CD/BE) and the goal is to modify the track between those stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair assigned to the button press (AB/CD/BE)
2. Check the relationship state between the pair's stations:
   - If **direct** (track exists), remove the track
   - If **indirect** or **disconnected**, add a track between the pair (or via intermediate station if disconnected)

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)
- For disconnected states, verify a connecting track is added (direct or via intermediate station)

## Constraints / Guardrails
- This skill assumes the inspection pair is correctly mapped to the button
- Does not handle edge cases where button presses affect unrelated tracks
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path)

## Output
- Updated track map with the inspection pair's track toggled based on relationship state
