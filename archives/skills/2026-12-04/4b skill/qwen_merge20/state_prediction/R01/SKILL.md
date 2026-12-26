

```markdown
# Track Map Skill for Instance R01

## Application Procedure

1. **Identify Inspection Pairs:**  
   - K1: AB  
   - K2: CD  
   - K3: BE  

2. **Determine Pair Classification Before Press:**  
   - **Direct:** Track exists between the pair's stations.  
   - **Indirect:** No direct track, but stations are connected via other tracks (e.g., BE is indirectly connected via CD/DE).  
   - **Disconnected:** No route connects the stations.  

3. **Apply Button Press Logic:**  
   - **K1 (AB):** Toggles the track between A and B.  
   - **K2 (CD):** Toggles the track between C and D.  
   - **K3 (BE):** Toggles the track between B and E.  

4. **Check for Indirect Path Effects:**  
   - If the pair is indirectly connected (e.g., BE via CD/DE), pressing K3 may remove a track in the indirect path (e.g., CD).  

5. **Evaluate Terminal Reward:**  
   - Achieve the goal (AD, AE, BC, BD, BE) within the action budget. A reward of 1 confirms success; 0 indicates failure.

---

## Conditional Rules

### 1. **Button Action Logic**  
- **Toggle Rule:**  
  - Pressing a button (K1/K2/K3) adds or removes the track between its assigned pair (AB/CD/BE).  
  - If the track exists, it is removed; if absent, it is added.  

- **Exception for Indirect Paths:**  
  - If the pair is indirectly connected (e.g., BE via CD/DE), pressing K3 may remove a track in the indirect path (e.g., CD).  

### 2. **Pair Classification**  
- **Direct:**  
  - Track exists between the pair (e.g., CD is present).  
- **Indirect:**  
  - No direct track, but stations are connected via other tracks (e.g., BE is connected via CD/DE).  
- **Disconnected:**  
  - No route connects the stations (e.g., AB is absent and not connected via other tracks).  

### 3. **State-Dependent Effects**  
- **K3 (BE):**  
  - If BE is **direct** (present), pressing K3 removes it (e.g., step 1).  
  - If BE is **indirect** (via CD/DE), pressing K3 may remove a track in the indirect path (e.g., CD).  
- **K1 (AB):**  
  - If AB is **direct**, pressing K1 removes it.  
  - If AB is **disconnected**, pressing K1 may add a track unrelated to AB (e.g., AE).  

### 4. **Goal Alignment**  
- **Success (Reward = 1):**  
  - Achieve the goal (AD, AE, BC, BD, BE) within the budget.  
- **Failure (Reward = 0):**  
  - Miss the goal or exceed the budget.  

---

## Unresolved Cases

1. **K1 (AB) Adds AE:**  
   - Pressing K1 (AB) in step 3 adds AE, which is unrelated to AB. This contradicts the toggle rule and may indicate a side effect or error in the trajectory.  

2. **K2 (CD) Removes AC:**  
   - Pressing K2 (CD) in step 1 removes AC, which is not part of the CD pair. This suggests the button may affect tracks in the current map's connectivity, not strictly the inspection pair.  

3. **K3 (BE) Removes CD:**  
   - Pressing K3 (BE) in step 2 removes CD, which is part of the indirect path between B and E. This indicates the button may target tracks in the indirect path, not just the direct BE track.  

4. **K2 (CD) Adds BC:**  
   - Pressing K2 (CD) in step 5 adds BC, which is unrelated to CD. This suggests the button's effect may depend on the map state or include secondary actions.  

---

## Evidence and Notes

- **Trajectory H01:**  
  - K3 (BE) consistently removes BE (direct → disconnected).  
  - K1 (AB) and K2 (CD) have no clear effect, suggesting context-dependent behavior.  

- **Trajectory H02:**  
  - K3 (BE) removes CD (part of the indirect path between B and E).  
  - K1 (AB) may add tracks unrelated to the pair (e.g., AE).  

- **Trajectory H05:**  
  - K1 (AB) toggles AB, but step 4 adds AE, indicating possible side effects.  

- **Terminal Reward:**  
  - A reward of 1 confirms the goal is achieved within the budget.  
  - A reward of 0 indicates the goal was not met, possibly due to incorrect track modifications.  

---

## Conclusion

The skill assumes that each button press toggles the track between its assigned pair (AB/CD/BE). However, anomalies exist where the button may affect tracks in the current map's connectivity (e.g., removing CD when BE is indirectly connected). The classification of pairs (direct/indirect/disconnected) depends on the presence of a direct track or indirect connections. The terminal reward confirms whether the goal is achieved within the budget, with unresolved cases requiring further evidence to clarify the button's true behavior.