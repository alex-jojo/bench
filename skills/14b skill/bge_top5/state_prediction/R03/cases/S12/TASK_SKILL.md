<trajectory_skill id="H10">


### Provisional Skill for Button Actions

**Observed Rules from Trajectory H10:**

1. **K1 (AB):**
   - If **A-B are indirectly connected** (e.g., via D), **remove BE** (observed in step 1).
   - If **A-B are disconnected**, **add AC** (observed in step 5).

2. **K3 (BE):**
   - If **B-E are disconnected**, **add DE** (observed in step 2).
   - If **B-E are indirectly connected** (e.g., via D), **remove BD** (observed in step 3).

3. **K2 (CD):**
   - If **C-D are disconnected**, **remove BD** (observed in step 4).
   - If **C-D are indirectly connected** (e.g., via A), **add CD** (observed in step 6).
   - If **C-D are directly connected**, **add AE** (observed in step 7).

**Applicability and Uncertainties:**
- These rules apply **specifically to the observed states in H10**. For example, K2's effect on BD when C-D are disconnected may not generalize to other maps.
- **Unresolved cases**: No evidence confirms whether K1's effect on BE (when indirect) is consistent across other maps, or if K2's addition of AE (when direct) is universal. Further testing is needed to validate these patterns. 

**Cited Evidence**:  
- Trajectory H10 steps 1–7 demonstrate these relationships and edits.  
- Failed episodes or other trajectories could reveal exceptions.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance

**Supported Rule:**  
- **Button K2 (CD)**: When the relationship between C and D is *indirect*, pressing K2 adds the track **CD**.  

**Observations from Trajectory H11:**  
- **Step 5**: Before: `["AC", "AD", "DE"]` (C and D are connected via A → indirect). Pressing K2 (CD) added `CD`, making the relationship direct.  
- This aligns with the rule: *indirect → add CD*.  

**Unresolved Cases:**  
- Other button presses (K1, K3) and relationship states (direct, disconnected) lack consistent patterns in this trajectory.  
- **Step 6**: Pressing K2 (CD) when the relationship is *direct* (CD already exists) added `AE` instead of removing CD, contradicting a potential "direct → remove CD" rule.  

**Evidence and Limitations:**  
- The rule for K2 is supported by one observed step (H11, Step 5).  
- No evidence rules out alternative explanations (e.g., K2 might target other tracks in different states).  
- The trajectory’s reward (`0`) suggests the goal was not met, but this does not invalidate the derived rule.  

**Future Application:**  
Use the rule for K2 (CD) when the relationship is indirect. For other buttons or relationships, further data is needed.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Button Actions in Trajectory H12

#### Supported Rules
1. **K3 (BE) Button**:
   - **Direct Relationship (BE exists)**: Remove **BE**.  
     *Observed in H12 step 1* (before: `BE` present → after: `BE` removed).
   - **Disconnected Relationship (BE absent)**: Add **DE**.  
     *Observed in H12 step 3* (before: `BE` absent → after: `DE` added).

2. **K2 (CD) Button**:
   - **Disconnected Relationship (C–D no path)**: Remove **BD**.  
     *Observed in H12 step 2* (before: C–D disconnected → after: `BD` removed).
   - **Indirect Relationship (C–D connected via E)**: Add **CD**.  
     *Observed in H12 step 4* (before: C–D connected via `CE` and `DE` → after: `CD` added).
   - **Direct Relationship (CD exists)**: Add **AE**.  
     *Observed in H12 step 5* (before: `CD` present → after: `AE` added).

3. **K1 (AB) Button**:
   - **Direct Relationship (AB exists)**: Remove **AD**.  
     *Observed in H12 step 6* (before: `AB` present → after: `AD` removed).

#### Applicability
- These rules apply **specifically to the trajectory H12** and are inferred from the observed transitions. For example, pressing **K2** when the relationship between **C–D** is disconnected (no path) removes **BD**, but this may not generalize to other maps unless confirmed by additional data.

#### Unresolved Cases
- **K2 (CD)**: The rule for **indirect** (C–D connected via E) and **disconnected** (no path) relationships are tested in H12, but the rule for **direct** (CD exists) is untested in other contexts (e.g., if CD is present but not connected via E).  
- **K1 (AB)**: Only tested when AB is direct (AB exists). The effect of pressing K1 when AB is disconnected (no track) is untested.
- **K3 (BE)**: The rule for **indirect** (B–E connected via other stations) is untested in this trajectory.

#### Summary
- **Tested**: K3 (direct → remove BE; disconnected → add DE), K2 (disconnected → remove BD; indirect → add CD; direct → add AE), K1 (direct → remove AD).
- **Untested**: K2 (direct → add AE in other scenarios), K1 (disconnected), K3 (indirect).  
- **Evidence**: Trajectory H12 steps 1–6 confirm these rules. Further data is needed to generalize.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Button Press Effects on Track Connections

**Observed Rules:**
- **K1 (AB):** When AB is *direct* (track exists), pressing K1 removes a track connected to **A** or **B**.  
  - *Example:* In trajectory H14, K1 removed **AD** (connected to A) from the initial map where AB was direct.  
- **K3 (BE):** Regardless of whether BE is *direct* or *disconnected*, pressing K3 removes a track connected to **B** or **E**.  
  - *Examples:*  
    - K3 removed **BC** (connected to B) when BE was direct (step 2).  
    - K3 removed **BC** (connected to B) again when BE was disconnected (step 3).  

**Unresolved Cases:**
- **K2 (CD):** The only observed action (step 4) added **AE** when CD was direct. This does not align with the pattern of removing tracks connected to C or D. This may indicate an untested rule or an exception.  

**Applicability:**  
- The rules for K1 and K3 are supported by the trajectory.  
- K2’s effect remains uncertain based on the provided evidence.  

**Trajectory Evidence:**  
- H14: K1 (direct AB) → removed AD (connected to A).  
- H14: K3 (direct BE) → removed BC (connected to B).  
- H14: K3 (disconnected BE) → removed BC (connected to B).  
- H14: K2 (direct CD) → added AE (no clear connection to C/D).  

**Conclusion:**  
Pressing K1 or K3 removes a track connected to the inspection pair’s stations (A/B for K1, B/E for K3). K2’s behavior requires further testing.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill

**Button K3:**  
- **When the inspection pair BE is in a direct relationship (track BE exists):**  
  Pressing K3 **removes** the track BE.  
- **When the inspection pair BE is in a disconnected relationship (no track or path between B and E):**  
  Pressing K3 **adds** the track DE.  
- **When the inspection pair BE is in an indirect relationship (path exists via other stations):**  
  Pressing K3 **removes** the track AD.  

**Button K1:**  
- **When the inspection pair AB is in a direct relationship (track AB exists):**  
  Pressing K1 **removes** the track AD.  

**Button K2:**  
- **When the inspection pair CD is in a direct relationship (track CD exists):**  
  Pressing K2 **adds** the track AE.  

---

### Evidence and Observations  
- **Trajectory H19** confirms:  
  - **K3 (BE):**  
    - Step 1: Direct → remove BE.  
    - Step 2: Disconnected → add DE.  
    - Step 3: Indirect → remove AD.  
  - **K1 (AB):**  
    - Step 4: Direct → remove AD.  
  - **K2 (CD):**  
    - Step 5: Direct → add AE.  

---

### Unresolved Cases  
- The rules for K3 when the inspection pair is **indirect** (removing AD) and for K1 (removing AD) are not clearly explained by the inspection pair. These edits may depend on other contextual factors not captured by the inspection pair relationship alone.  
- No evidence is provided for K3 or K1 in **indirect** or **disconnected** states beyond the observed steps.  

---

### Conclusion  
The observed rules align with the trajectory, but the exact logic for track selection (e.g., removing AD) remains ambiguous. Further data would be needed to generalize these patterns.
</trajectory_skill>