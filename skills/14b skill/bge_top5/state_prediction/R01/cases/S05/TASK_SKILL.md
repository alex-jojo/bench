<trajectory_skill id="H06">


### Provisional Skill for Instance H06

**Supported Rules:**
- **K1 (AB):**  
  - *If the relationship between A and B is direct (track AB exists), pressing K1 removes AB.*  
  - Evidence: Step 2 of H06 (before: AB present → after: AB removed).  

- **K3 (BE):**  
  - *If the relationship between B and E is direct (track BE exists), pressing K3 removes BE.*  
  - Evidence: Step 1 of H06 (before: BE present → after: BE removed).  

**Unresolved Cases:**
- **K2 (CD):**  
  - *When the relationship between C and D is disconnected (no direct or indirect path), pressing K2 adds a track (e.g., BC in Step 3 of H06).*  
  - *When the relationship is indirect (C-D connected via B), pressing K2 adds a track unrelated to the inspection pair (e.g., AD in Step 5 of H06).*  
  - **No consistent rule for K2** based on current evidence; the target track varies (BC, AD) depending on the state.  

**Conclusion:**  
Pressing K1 or K3 removes the direct track between their inspection pairs if it exists. For K2, the action depends on the state but often adds a track that may indirectly connect the inspection pair or serve another purpose. Further data is needed to generalize K2’s behavior.  

**Trajectory Evidence:**  
- H06 Steps 1–2 confirm direct-removal rules for K1 and K3.  
- H06 Steps 3–5 show K2’s variable behavior (adding BC, AD).
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
### Skill: Button Effects Based on Inspection Pair Relationships

**K3 (BE):**
- **If the relationship between B and E is direct (BE exists):** Remove BE.
- **If the relationship is disconnected (no path):** Add BE.
- **If the relationship is indirect (path exists via other stations):** Remove a track from the existing path between B and E (e.g., DE in trajectory H11 step 1).

**K2 (CD):**
- **If the relationship between C and D is direct (CD exists):** Remove a track connected to C or D (e.g., AC in H11 step 2).
- **If the relationship is disconnected (no path):** Add a track connected to C or D (e.g., BC in H11 step 7).
- **If the relationship is indirect (path exists via other stations):** Add a track connected to C or D (e.g., AD in H11 step 8).

**K1 (AB):**
- **If the relationship between A and B is disconnected:** Add a track connected to A or B (e.g., AE in H11 step 3).
- **If the relationship is indirect (path exists via other stations):** Remove a track not directly related to AB (e.g., CD in H11 step 5). *Note: This is untested and may not generalize.*

**Evidence:**
- K3's behavior is supported by steps H11.1, H11.4, and H11.6.
- K2's behavior is supported by steps H11.2, H11.7, and H11.8.
- K1's behavior is partially supported (H11.3) but lacks consistent patterns in other steps.
```
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Button Actions

**Supported Rules:**

1. **K1 (AB):**  
   - **When** the relationship between A and B is **direct** (track AB exists), **remove AB**.  
   - *Evidence:* Trajectory H12, step 3: AB was present before K1 press, and removed afterward.  

2. **K3 (BE):**  
   - **When** B and E are **disconnected** (no track BE and no alternative route), **add BE**.  
   - **When** B and E are **directly connected** (track BE exists), **remove BE**.  
   - *Evidence:* Trajectory H12, steps 1 (added BE) and 4 (removed BE).  

3. **K2 (CD):**  
   - **When** C and D are **disconnected**, **add BC**.  
   - *Evidence:* Trajectory H12, step 2: CD was disconnected, and BC was added.  

**Unresolved Cases:**  
- **K2 (CD):** No evidence for actions when C and D are **directly connected** or **indirectly connected**.  
- **K1 (AB):** No evidence for actions when A and B are **disconnected** or **indirectly connected**.  

**Applicability:**  
- Rules apply to the observed relationships in the trajectory.  
- Other scenarios (e.g., K2 with CD connected) remain untested and require further data.  

**Trajectory ID:** H12.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: K3's Rule for BE Relationship

**Supported Rules:**
- **K3 (BE):**  
  - If the relationship between B and E is **direct** (BE exists), the button press **removes BE** (e.g., step 1: `BE` removed from `["AB","BD","BE","DE"]` → `["AB","BD","DE"]`).  
  - If the relationship is **indirect** (B and E connected via other stations, e.g., B-D-E), the button press **removes a track from the indirect path** (e.g., step 2: `DE` removed from `["AB","BD","DE"]` → `["AB","BD"]`).  
  - If the relationship is **disconnected** (no path between B and E), the button press **adds BE** (e.g., step 4: `BE` added to `["BD"]` → `["BD","BE"]`).  

**Unresolved Cases:**  
- **K1 (AB):**  
  - Direct: Removes AB (step 3: `AB` removed from `["AB","BD","BE","DE"]` → `["BD","BE","DE"]`).  
  - Disconnected: Observed to add **AE** instead of AB (step 5: `AE` added to `["BD","BE"]` → `["AE","BD","BE"]`). This contradicts the expected rule of adding AB.  
- **K2 (CD):**  
  - Disconnected: Observed to add **BC** instead of CD (step 6: `BC` added to `["AE","BD","BE"]` → `["AE","BC","BD","BE"]`). No consistent pattern identified.  

**Conclusion:**  
K3’s behavior is fully determined by the relationship of its inspection pair (BE). K1 and K2’s rules are **untested or inconsistent** in this trajectory. Further data is needed to confirm their behavior.  

**Cited Trajectory:**  
- H16: Steps 1, 2, 4 (K3), 3 (K1), 5 (K1), 6 (K2).
</trajectory_skill>

<trajectory_skill id="H19">


**Skill: Pressing K2 (CD) toggles tracks connected to C or D based on the relationship between C and D. If C and D are directly connected (direct), remove a track connected to C or D (e.g., AC in H19 step 1). If indirectly connected (indirect), add a track connected to C or D (e.g., BC in H19 step 5).**

**Evidence from H19:**  
- **Step 1**: K2 pressed when CD was direct (CD present). Result: AC (connected to C) removed.  
- **Step 5**: K2 pressed when CD was indirect (C-D via B). Result: BC (connected to C) added.  
- **Step 6**: K2 pressed when CD was indirect (C-D via E and B). Result: AD (connected to D) added.  

**Unresolved Cases:**  
- The exact track edited (e.g., AC vs. BC vs. AD) depends on the current map state, not a fixed rule.  
- No evidence yet for K1 or K3's behavior beyond H19.  

**Applicability:**  
This rule applies to K2 in scenarios where the CD relationship is direct or indirect. Other buttons require further data.
</trajectory_skill>