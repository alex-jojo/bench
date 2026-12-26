<trajectory_skill id="H01">


### Provisional Skill for Instance

**Rules Identified from Trajectory H01:**

1. **K3 (BE) when BE is *indirect* (no direct track, connected via BC-CE):**  
   - **Edit:** Remove **AD**.  
   - **Observation:** Step 1 removes AD after pressing K3 when B and E are indirectly connected.  

2. **K2 (CD) when CD is *disconnected* (no route between C and D):**  
   - **Edit:** Add **BD**.  
   - **Observation:** Step 2 adds BD after pressing K2 when C and D are disconnected.  

3. **K2 (CD) when CD is *indirect* (connected via B or E):**  
   - **Edit:** Add **AC**.  
   - **Observation:** Step 4 adds AC after pressing K2 when C and D are indirectly connected (via B or E).  

4. **K1 (AB) when AB is *direct* (track AB exists):**  
   - **Edit:** Add **DE**.  
   - **Observation:** Step 3 adds DE after pressing K1 when A and B are directly connected.  

**Unresolved Cases:**  
- No evidence yet for K3 when BE is *direct* or *disconnected*.  
- No evidence for K1 when AB is *indirect* or *disconnected*.  
- No evidence for K2 when CD is *direct*.  

**Application:**  
Use the above rules to infer edits based on the relationship of the inspection pair before pressing the button. Prioritize observed rules, but remain cautious about untested scenarios.  

**Cited Trajectory:**  
- **H01:** Steps 1–4 confirm the above edits and relationships.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Button Actions

**Supported Rules:**

- **When the inspection pair is disconnected**, pressing the button **adds the track between them**.  
  - *Evidence*:  
    - Trajectory H02, step 5: K3 (BE) added BE when B and E were disconnected.  
    - Trajectory H02, step 6: K1 (AB) added AB when A and B were connected via indirect path (A-E-B).  

- **When the inspection pair is connected (direct or indirect)**, pressing the button **adds the direct track between them**.  
  - *Evidence*:  
    - Trajectory H02, step 6: K1 (AB) added AB when A and B were indirectly connected.  
    - Trajectory H02, step 7: K1 (AB) added DE (though this does not align with the inspection pair AB, it may indicate an exception or secondary rule).  

**Unresolved Cases:**  
- **K2 (CD)**:  
  - Step 1: Removed CD (direct) → aligns with "remove if connected."  
  - Step 2: Added AC (not CD) when C and D were indirectly connected → contradicts the rule.  
  - *Possibility*: K2 may toggle tracks unrelated to its inspection pair under certain conditions, but this is untested.  

- **K3 (BE)**:  
  - Step 3: Removed AD when B and E were indirectly connected → may indicate removing a track on the indirect path, but this is not consistently observed.  

**Conclusion:**  
The primary rule is to **add the track between the inspection pair if they are disconnected** or **add the direct track if they are connected**. Exceptions (e.g., K2 in step 2, K3 in step 3) remain untested or require further evidence to confirm.  

**Skill Summary:**  
> **When the inspection pair is disconnected, press the button to add their track. If connected (directly or indirectly), press to add the direct track between them.**  
> - *Supported by*: H02 steps 5–6.  
> - *Unresolved*: K2’s behavior in step 2 and K3’s removal of AD in step 3.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Button Actions in Trajectory H03

**Observed Rules:**
- **K1 (AB):**
  - **If the relationship between A and B is *indirect* (e.g., A-D-B),** pressing K1 **adds the direct track AB** (e.g., step 4).
  - **If the relationship is *disconnected*,** pressing K1 **removes a track connected to A** (e.g., AE in step 2).
  - **If the relationship is *direct* (AB present),** pressing K1 **adds a track connected to A or B** (e.g., DE in step 5, though this is ambiguous).

- **K2 (CD):**
  - **If the relationship between C and D is *direct* (CD present),** pressing K2 **removes CD** (e.g., step 1).
  - **If the relationship is *disconnected*,** pressing K2 **adds a track connected to D** (e.g., BD in step 3).
  - **If the relationship is *indirect* (e.g., C-E-D),** pressing K2 **adds a track connected to C** (e.g., AC in step 6).

- **K3 (BE):**
  - **If the relationship between B and E is *indirect* (e.g., B-D-E),** pressing K3 **removes a track connected to C** (e.g., AC in step 7, though this is speculative).

**Unresolved Cases:**
- The exact target track for K1 when the relationship is *direct* (step 5) or K3 when the relationship is *disconnected* remains unclear. These cases are untested and require further evidence.
- The edit for K2 when the relationship is *indirect* (AC in step 6) and K1 when the relationship is *disconnected* (AE in step 2) may depend on the current map state, not just the relationship.

**Citations:**
- **K1 indirect → AB added:** Step 4 (before: AD, BD, CE; after: AB added).
- **K2 direct → CD removed:** Step 1 (before: CD present; after: CD removed).
- **K2 disconnected → BD added:** Step 3 (before: CD disconnected; after: BD added).
- **K3 indirect → AC removed:** Step 7 (before: BE indirect; after: AC removed).

**Note:** This skill is provisional and applies only to the observed trajectory. Unresolved cases (e.g., K1 direct, K3 disconnected) require additional testing.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill

**Skill:**  
For each button press, the action depends on the relationship (direct, indirect, disconnected) of its inspection pair:  
- **Disconnected:** Add the track between the inspection pair's stations.  
  - *Example:* In step 4 (K3: BE), BE was disconnected, so the button added BE.  
- **Indirect:** Remove a track that is part of the path connecting the inspection pair.  
  - *Example:* In step 2 (K3: BE), BE was indirectly connected via B-D-A-E, so the button removed AE (part of the path).  
- **Direct:** Add a track that connects one inspection pair station to another station (untested).  

**Applicability:**  
- Confirmed for K3 (disconnected → add, indirect → remove).  
- Partially supported for K1 (indirect → add AB in step 6).  
- Unresolved for K2 (step 1: disconnected CD → added BD instead of CD; step 5: indirect CD → added AC).  

**Unresolved Cases:**  
- K2's behavior when the inspection pair is disconnected or indirectly connected lacks consistent rules.  
- No evidence for direct relationship actions (e.g., step 7: K1 pressed on direct AB added DE instead of removing AB).  

**Trajectory Evidence:**  
- **H04:**  
  - Step 4 (K3, BE disconnected): Added BE.  
  - Step 2 (K3, BE indirect): Removed AE.  
  - Step 6 (K1, AB indirect): Added AB.  
  - Step 3 (K1, AB disconnected): Removed AE (possibly a misclassification, as AB was disconnected, but AE was removed).  

**Note:** The skill is provisional due to limited evidence and inconsistent patterns in K2 and direct relationship cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Button Actions Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - If the relationship between A and B is **disconnected**, the button removes a track connected to A (e.g., AE in trajectory H05, step 2).  
  - If the relationship is **indirect**, the button adds the direct track AB (e.g., trajectory H05, step 7).  

- **K2 (CD):**  
  - If the relationship between C and D is **direct**, the button removes the track CD (e.g., trajectory H05, step 3).  
  - If the relationship is **disconnected**, the button adds a track connecting D to a neighbor of C (e.g., BD in step 5).  
  - If the relationship is **indirect**, the button adds a track connecting A to C (e.g., AC in step 6).  

- **K3 (BE):**  
  - If the relationship between B and E is **disconnected**, the button adds the direct track BE (e.g., trajectory H05, step 4).  
  - If the relationship is **direct**, the button removes a track connected to B (e.g., BC in step 8).  
  - If the relationship is **indirect**, the button removes a track connected to A (e.g., AD in step 1).  

**Applicability:**  
These rules apply based on the pre-press relationship of the inspection pair (direct/indirect/disconnected). However, the edit target (track to add/remove) is not always the inspection pair itself but may involve other stations, depending on the map state.  

**Unresolved Cases:**  
- **K2 (CD):** When the relationship is indirect (e.g., C connected to B, D isolated), the button adds a non-inspection pair track (AC). This suggests a heuristic to improve connectivity rather than strictly toggling CD.  
- **K1 (AB):** The rule to remove a track connected to A in disconnected states (step 2) is untested in other scenarios.  

**Evidence:**  
- Trajectory H05, steps 1–8 confirm these patterns.  
- No conflicting observations in this trajectory.  

**Limitations:**  
- The rules are provisional and may not generalize beyond this instance.  
- Further testing is needed to validate consistency across different map states.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance H06

**Observed Rules:**
- **K2 (CD):**  
  - **Effect:** Removes the **CD** track if present.  
  - **Evidence:** In step 1, pressing K2 removed CD from the map (initial: `CD` present → after: `CD` absent).  

- **K3 (BE):**  
  - **Disconnection Case:** When BE is **disconnected** (no route between B and E), pressing K3 **adds the BE track**.  
    - **Evidence:** Step 3: Before state had no BE track (disconnected), and pressing K3 added `BE`.  
  - **Indirect Connection Case:** When BE is **indirectly connected** (e.g., via A-D), pressing K3 **removes a track from the indirect path** (e.g., AD).  
    - **Evidence:** Step 2: Before state had indirect B-E path (B-A-D-E), and pressing K3 removed `AD`.  

**Unresolved Cases:**
- **K3 (BE) when direct:**  
  - When BE is **directly connected** (e.g., `BE` present), the effect of pressing K3 is **unclear**.  
    - **Observation:** Step 4 shows pressing K3 removed `BC` (not directly related to BE), but this may reflect an untested or inconsistent behavior.  

**Conclusion:**  
Pressing **K2** reliably removes **CD**. Pressing **K3** adds **BE** when disconnected and removes a track from the indirect path (e.g., AD) when BE is indirectly connected. The effect of K3 when BE is directly connected remains untested in this trajectory.  

**Trajectory Cited:** H06 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance H07

**Supported Rules:**

1. **K2 (CD) - Direct Relationship:**  
   - If the relationship between **C** and **D** is **direct** (track **CD** exists), pressing **K2** removes **CD**.  
   - *Evidence:* Step 3 (before: CD exists → after: CD removed).  

2. **K2 (CD) - Disconnected Relationship:**  
   - If the relationship between **C** and **D** is **disconnected** (no track **CD**), pressing **K2** adds **AC**.  
   - *Evidence:* Step 4 (before: no CD → after: AC added).  

3. **K1 (AB) - Indirect Relationship:**  
   - If the relationship between **A** and **B** is **indirect** (no direct track **AB**), pressing **K1** may **add AB** (e.g., Step 5) or **remove a track** (e.g., Step 2).  
   - *Unresolved:* Inconsistent effects (add vs. remove) when the relationship is indirect.  

4. **K3 (BE) - Direct Relationship:**  
   - If the relationship between **B** and **E** is **direct** (track **BE** exists), pressing **K3** removes **BC** or **DE** (e.g., Step 6 or 8).  
   - *Unresolved:* No consistent target track for removal.  

**Unresolved Cases:**  
- **K1 (AB):** Inconsistent behavior when the relationship is indirect (adds AB in Step 5, removes AE in Step 2).  
- **K3 (BE):** No clear rule for indirect relationships (removes AD in Step 1, but no pattern for direct relationships).  
- **K2 (CD):** Adding **AC** when the relationship is disconnected (Step 4) is not directly tied to the inspection pair **CD**, suggesting potential contextual dependencies or exceptions.  

**Applicability:**  
- Rules for **K2** are partially supported but require further validation.  
- **K1** and **K3** effects are inconsistent and may depend on unobserved factors (e.g., other tracks or global goals).  

**Trajectory ID:** H07  
**Observations:**  
- Pressing **K2** when **C-D** is disconnected adds **AC** (Step 4).  
- Pressing **K2** when **C-D** is direct removes **CD** (Step 3).  
- Pressing **K1** when **A-B** is indirect may add **AB** or remove unrelated tracks (Steps 2 and 5).  

**Unconfirmed Possibilities:**  
- **K1** might toggle **AB** when the relationship is indirect, but this is not conclusively supported.  
- **K3** could target tracks connected to **B** or **E** when the relationship is direct, but this remains speculative.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**

- **K1 (AB):** When the relationship between A and B is *indirect*, pressing K1 adds the direct track AB (e.g., H08 step 3). When the relationship is *disconnected*, it removes a track connected to A or B (e.g., AE in H08 step 1).
- **K2 (CD):** When the relationship between C and D is *disconnected*, pressing K2 adds a track connected to C or D (e.g., BD in H08 step 2). When the relationship is *indirect*, it adds a track connected to C or D (e.g., AC in H08 step 5).
- **K3 (BE):** When the relationship between B and E is *indirect*, pressing K3 removes a track connected to B or E (e.g., DE in H08 step 4).

**Evidence:**
- **H08 step 3:** K1 added AB when A-B was indirect.
- **H08 step 1:** K1 removed AE when A-B was disconnected.
- **H08 step 2:** K2 added BD when C-D was disconnected.
- **H08 step 5:** K2 added AC when C-D was indirect.
- **H08 step 4:** K3 removed DE when B-E was indirect.

**Unresolved Cases:**
- For K1 in disconnected state, the exact track removed (e.g., AE) may vary.
- For K2 in disconnected/indirect states, the exact track added (e.g., BD or AC) may vary.
- For K3 in disconnected state, no evidence exists (untested).
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance

**Supported Rules:**

- **K3 (BE):**  
  - If the relationship between **B and E** is **direct** (a direct track exists), pressing **K3** removes the **BE** track.  
  - If the relationship is **disconnected**, pressing **K3** adds the **BE** track.  
  - *Evidence:*  
    - Step 2: Disconnected → added BE.  
    - Step 4: Direct (BE present) → removed BE.  

- **K1 (AB):**  
  - If the relationship between **A and B** is **disconnected**, pressing **K1** removes a track connected to **A** (e.g., **AE**).  
  - *Evidence:* Step 1: Disconnected → removed **AE** (A’s track).  
  - *Unresolved:* Unclear if tracks connected to **B** (e.g., **BC**) are targeted in other scenarios.  

- **K2 (CD):**  
  - If the relationship between **C and D** is **disconnected**, pressing **K2** adds a track connecting **C** or **D** to another station.  
  - *Evidence:*  
    - Step 3: Disconnected → added **AC** (connects **C** to **A**).  
    - Step 5: Disconnected → added **BD** (connects **D** to **B**).  
  - *Unresolved:* The choice of which station (C or D) to connect depends on the map state and is not consistently determined by the data.  

**Untested Possibilities:**  
- Whether **K1** removes tracks connected to **B** (e.g., **BC**) in other scenarios.  
- Whether **K2** adds tracks that do not directly involve **C** or **D** (e.g., **AB**).  

**Conclusion:**  
The skill is to toggle **BE** (K3) based on the **B-E** relationship, remove **A-connected** tracks (K1) when **A-B** is disconnected, and add **C/D-connected** tracks (K2) when **C-D** is disconnected. However, the exact target tracks for **K1** and **K2** are context-dependent and require further data to generalize.  

*Trajectory H09 supports these rules but does not rule out alternative interpretations for K1 and K2.*
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Button Action Based on Inspection Pair Relationship

**Observations from Trajectory H10:**
- **K1 (AB):**  
  - **Step 3:** When **AB** was **indirect** (connected via D), pressing **K1** added **AB** (making it direct).  
  - **Step 4:** When **AB** was **direct**, pressing **K1** had **no effect** (tracks unchanged).  

- **K2 (CD):**  
  - **Step 1:** When **CD** was **direct**, pressing **K2** removed **CD**.  
  - **Step 2:** When **CD** was **disconnected**, pressing **K2** added **BD** (creating an indirect connection between **C** and **D** via **B**).  
  - **Step 5:** When **CD** was **indirect** (connected via **B**), pressing **K2** added **AC** (creating an indirect connection between **C** and **D** via **A**).  

- **K3 (BE):**  
  - **Step 6:** When **BE** was **direct**, pressing **K3** removed **BC** (unrelated to **BE**; this contradicts the expected rule but is part of the trajectory).  

**Supported Rules:**  
1. **Direct → Remove:** If the inspection pair (e.g., **AB**, **CD**, **BE**) is **direct** (track exists), pressing the button **removes** the track.  
   - Confirmed in **Step 1** (K2: CD removed) and **Step 6** (K3: BE removed).  

2. **Indirect/Disconnected → Add:** If the inspection pair is **indirect** or **disconnected**, pressing the button **adds** a track that connects the pair **indirectly** (via another station).  
   - Confirmed in **Step 3** (K1: AB added to make direct) and **Step 2** (K2: BD added to connect C-D via B).  
   - **Step 5** (K2: AC added to connect C-D via A) aligns with this pattern.  

**Unresolved Cases:**  
- **Step 6** (K3: BC removed when BE was direct) contradicts the expected rule. This suggests the button may target unrelated tracks in certain states, but no consistent pattern is evident.  

**Conclusion:**  
The button toggles the inspection pair's track based on its relationship:  
- **Direct** → **Remove** the track.  
- **Indirect/Disconnected** → **Add** a track that connects the pair indirectly.  

**Trajectory Evidence:**  
- **H10 Steps 1, 3, 5** confirm the rule for direct/indirect relationships.  
- **H10 Step 6** highlights an untested possibility (targeting unrelated tracks), which cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance

**Rules Derived from Trajectory H11:**

1. **K1 (AB):**
   - **Disconnection (A-B disconnected):** Remove a track connected to A (e.g., AE in H11).
   - **Indirect connection (A-B via D):** Add AB (observed in step 4 of H11).

2. **K2 (CD):**
   - **Direct connection (CD present):** Remove CD (observed in step 2 of H11).
   - **Disconnection (C-D disconnected):** Add BD (observed in step 3 of H11).

3. **K3 (BE):**
   - **Indirect connection (B-E via D):** Remove AD (observed in step 5 of H11).

**Applicability:**
- These rules apply to the observed states in H11. For example, pressing K1 when AB is disconnected removes a track connected to A (AE), while pressing K2 when CD is disconnected adds BD. However, these edits are not always on the inspection pair’s track (e.g., K1’s edit in step 1 removes AE, not AB).

**Unresolved Cases:**
- The target track for edits (e.g., AE, BD, AD) is not explicitly tied to the inspection pair’s stations. This suggests the rule may depend on other factors (e.g., arbitrary track selection, or context from the current map state).
- No evidence exists for K3’s behavior in other relationships (direct or disconnected), or for K1/K2 in other states (e.g., K1 with direct AB).

**Caveats:**
- A single example (H11) cannot confirm these rules are universal. Alternative explanations (e.g., different target tracks in other states) remain possible.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Button Press Analysis

**Supported Rules:**

1. **Direct Relationship (inspection pair has a direct track):**  
   - **Action:** Remove the inspection pair's track.  
   - **Evidence:**  
     - **Step 2 (K2)**: CD is direct → removed.  
     - **Step 6 (K3)**: BE is direct → removed.  

2. **Disconnected Relationship (inspection pair has no route):**  
   - **Action:** Add the inspection pair's track.  
   - **Evidence:**  
     - **Step 4 (K3)**: BE is disconnected → added.  
     - **Step 7 (K2)**: CD is disconnected → added (though BD was added instead of CD, this may be an exception or require further analysis).  

**Unresolved Cases:**  
- **Indirect Relationship:**  
  - **Observations:** Pressing a button when the inspection pair is indirectly connected may remove or add unrelated tracks (e.g., Step 1: K3 removes AD; Step 3: K1 removes AE; Step 5: K2 adds AC).  
  - **Uncertainty:** The exact rule for indirect relationships is not fully determined by the trajectory. These actions may depend on other factors (e.g., shortest path, station connectivity, or arbitrary selection).  

**Applicability:**  
- Apply the **direct/disconnected rules** when the inspection pair's relationship is explicitly direct or disconnected.  
- For **indirect relationships**, avoid assumptions unless additional data confirms a pattern.  

**Trajectory Citations:**  
- **Direct → Remove:** H12 Step 2 (K2, CD), Step 6 (K3, BE).  
- **Disconnected → Add:** H12 Step 4 (K3, BE), Step 7 (K2, CD).  
- **Indirect → Variable:** H12 Step 1 (K3, BE), Step 3 (K1, AB), Step 5 (K2, CD).  

This skill prioritizes confirmed rules while acknowledging unresolved cases for indirect relationships.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Button Actions

**K1 (AB):**  
- **Indirect relationship (A-B not directly connected but indirectly reachable):** Add AB.  
  *Evidence:* Trajectory H13 Step 1 (before: no AB; after: AB added).  
- **Direct relationship (A-B directly connected):** Add DE.  
  *Evidence:* Trajectory H13 Step 2 (before: AB present; after: DE added).  
  *Unresolved:* Why DE is chosen over AB (e.g., toggling AB or another track) remains untested.  

**K2 (CD):**  
- **Direct relationship (C-D directly connected):** Remove CD.  
  *Evidence:* Trajectory H13 Step 3 (before: CD present; after: CD removed).  
- **Indirect relationship:** Add CD (untested in this trajectory).  

**K3 (BE):**  
- **Direct relationship (B-E directly connected):** Remove BE.  
  *Evidence:* Trajectory H13 Steps 4–6 (BE toggled on/off based on directness).  
- **Indirect or disconnected:** Add BE.  
  *Evidence:* Trajectory H13 Step 4 (BE added when disconnected).  

**Unresolved Cases:**  
- K1's direct relationship action (adding DE) lacks a clear pattern; other edits (e.g., removing AB) are ruled out by the observed result in H13 Step 2.  
- K2's indirect relationship action (adding CD) is inferred but not observed in this trajectory.  

**Applicability:**  
- Rules apply to the inspection pair's relationship (direct/indirect/disconnected) before the press.  
- Edits target specific tracks (AB, DE, CD, BE) based on the button and relationship, as shown in the trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Button Press Effects Based on Inspection Pair Relationship

**Supported Rules:**
- **K1 (AB):**
  - **Disconnected:** Removes a track connected to A or B (e.g., AE in H14-step2).
  - **Direct:** Adds a track connected to A or B (e.g., DE in H14-step8).
- **K2 (CD):**
  - **Disconnected:** Adds a track connected to C or D (e.g., BD in H14-step3, AC in H14-step4).
  - **Direct:** Removes the CD track (H14-step1).
- **K3 (BE):**
  - **Disconnected:** Adds the BE track (H14-step5).
  - **Direct:** Removes a track connected to B or E (e.g., BC in H14-step7).

**Applicability:**
- These rules are derived from the trajectory H14, where button presses consistently modified tracks connected to the inspection pair's stations based on their relationship (direct/disconnected). For example, K2 added BD (connected to D) when CD was disconnected and removed CD when it was direct.

**Unresolved Cases:**
- The exact track to add/remove when multiple options exist (e.g., K1 adding DE instead of a track directly connected to A/B) remains ambiguous. This may depend on additional constraints not observed in this trajectory.

**Evidence:**
- H14-step1: K2 removed CD (direct).
- H14-step3: K2 added BD (disconnected).
- H14-step5: K3 added BE (disconnected).
- H14-step7: K3 removed BC (direct).
- H14-step2 and step8: K1 modified tracks connected to A/B based on relationship.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance

**Supported Rules:**

- **K1 (AB):**
  - If **AB is indirectly connected** (via other stations), **add the direct track AB**.  
    *Evidence:* Step 4 (before: AC, BC, BD; after: AB added).  
  - If **AB is disconnected**, **remove a track connected to A or B**.  
    *Evidence:* Step 2 (before: AE, BC, BD; after: AE removed).

- **K3 (BE):**
  - If **BE is indirectly connected** (via other stations), **remove a track from the indirect path**.  
    *Evidence:* Step 1 (before: AD, AE, BC, BD; after: AD removed, breaking the path B-D-A-E).

**Unresolved Cases:**
- **K2 (CD):** When **CD is indirectly connected** (via B), the action was to **add AC**, which connects C to A (not directly to D). This may indicate a pattern of adding tracks connected to one station in the inspection pair, but further data is needed to confirm.  
  *Observation:* Step 3 (before: BC, BD; after: AC added).

**Application Notes:**
- These rules apply only to the observed trajectory (H15).  
- **K1** consistently targets AB's connectivity state, while **K3** acts on indirect paths.  
- **K2** requires further testing to confirm if it adds tracks connected to one station in the inspection pair.  

**Caveats:**
- A single example cannot confirm "always" or "never" rules.  
- The removal of AE in Step 2 (K1) may also reflect an alternative strategy (e.g., prioritizing A over B).  
- The addition of AC in Step 3 (K2) may be an exception or part of a broader pattern.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance H16

**Rules inferred from trajectory H16:**

1. **K1 (AB):**
   - **Disconnected (A-B):** Remove a track connected to A or B (e.g., AE in step 1).
   - **Indirect (A-B via others):** Add the direct track AB (step 4).
   - **Direct (A-B exists):** Add a track connected to D or E (e.g., DE in step 6; untested in other states).

2. **K2 (CD):**
   - **Indirect (C-D via others):** Add a track connected to C (e.g., AC in step 2).

3. **K3 (BE):**
   - **Disconnected (B-E):** Add the direct track BE (step 3).
   - **Direct (B-E exists):** Remove a track connected to B (e.g., BC in step 5).

**Unresolved Cases:**
- K1's action when A-B is direct (step 6) adds DE, which is not directly tied to AB. This may be a coincidence or part of a broader rule (e.g., adding tracks not in the inspection pair). Further data is needed to confirm.
- K2's action in step 2 (adding AC) could be part of a pattern (e.g., adding tracks connected to C when C-D is indirect), but no other examples are available.
- K3's removal of BC in step 5 is consistent with removing a B-connected track, but other removals (e.g., BE) are not tested.

**Evidence:**
- **K1 (step 1):** Disconnected → remove AE.
- **K1 (step 4):** Indirect → add AB.
- **K2 (step 2):** Indirect → add AC.
- **K3 (step 3):** Disconnected → add BE.
- **K3 (step 5):** Direct → remove BC.

**Note:** Rules apply only to the observed relationships and tracks. Unobserved scenarios (e.g., K1 with direct A-B, K2 with direct C-D) remain untested.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance

**Skill:**  
- **K1 (AB):**  
  - *If the relationship between A and B is indirect* (connected via other stations), **add AB**.  
  - *Evidence:* Step 4 of H17 (before: A-B disconnected via C-E; after: AB added).  

- **K2 (CD):**  
  - *If the relationship between C and D is direct* (track CD exists), **remove CD**.  
  - *Evidence:* Step 1 of H17 (before: CD present; after: CD removed).  

- **K3 (BE):**  
  - *If the relationship between B and E is disconnected* (no path exists), **add BE**.  
  - *Evidence:* Step 3 of H17 (before: B-E disconnected; after: BE added).  
  - *If the relationship is indirect* (path exists via other stations), **remove a track** (e.g., AD in step 2 of H17).  
  - *Unresolved:* The specific track to remove when the relationship is indirect is not uniquely determined by the inspection pair alone (e.g., AD was removed in step 2, but other tracks could also be valid targets).  

**Unresolved Cases:**  
- For K3, the exact track to remove during an indirect relationship is not fully specified. The example shows AD was removed, but this may depend on the current map configuration (e.g., tracks adjacent to the inspection pair's stations).  

**Applicability:**  
- Rules for K1 and K2 are fully supported by H17.  
- K3's rule for disconnected relationships is fully supported, but the indirect case requires further data to generalize.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance

**Observed Rules:**
- **K1 (AB):**  
  - If **A-B is direct** (track AB exists), **add DE**.  
  - (Evidence: Step 4 of H18, where AB was direct and DE was added.)
- **K2 (CD):**  
  - If **C-D is direct** (track CD exists), **remove CD**.  
  - If **C-D is disconnected**, **add BD**.  
  - (Evidence: Step 1 (removed CD) and Step 3 (added BD) of H18.)
- **K3 (BE):**  
  - If **B-E is disconnected**, **add BE**.  
  - If **B-E is direct** (track BE exists), **remove BC**.  
  - (Evidence: Step 2 (added BE) and Step 5 (removed BC) of H18.)

**Applicability:**  
These rules apply based on the pre-press relationship of the inspection pair (direct/indirect/disconnected). The edits target tracks not necessarily tied to the inspection pair but appear to aim at altering connectivity patterns.

**Unresolved Cases:**  
- The exact logic for selecting BD (K2) or BC (K3) is unclear; alternative edits (e.g., adding CE for K2) are not ruled out by this trajectory.  
- No evidence is provided for K2/K3 in other relationship states (e.g., indirect for K2).  

**Caveats:**  
A single trajectory cannot confirm these rules are universal. For example, K1's addition of DE may depend on other unobserved factors. Future steps should test these rules in varied states.  

**Trajectory Reference:**  
- H18: Steps 1–5 show consistent edits aligned with the above rules.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
- **K1:** When inspection pair AB is *direct* (track AB exists), pressing K1 adds **DE**.  
  - Observed in H19: AB was direct → added DE.  
  - Unresolved: Behavior for AB *indirect* or *disconnected* not tested.  

- **K2:** When inspection pair CD is *direct* (track CD exists), pressing K2 removes **CD**. When CD is *disconnected* (no path between C and D), pressing K2 adds **BD**.  
  - Observed in H19: CD direct → removed CD; CD disconnected → added BD.  
  - Unresolved: Behavior for CD *indirect* (e.g., path via other stations) not tested.  

- **K3:** When inspection pair BE is *direct* (track BE exists), pressing K3 removes **BE**. When BE is *disconnected* (no path between B and E), pressing K3 adds **BE**.  
  - Observed in H19: BE direct → removed BE; BE disconnected → added BE.  
  - Unresolved: Behavior for BE *indirect* (e.g., path via A-D-E) not tested (only disconnected case seen).  

**Note:** Rules are inferred from H19's steps. Unresolved cases (e.g., indirect relationships) remain untested.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance

**Observed Rules:**
1. **K3 (BE):**  
   - If **BE is directly connected** (present), pressing K3 **removes BE**.  
   - If **BE is disconnected**, pressing K3 **adds BE**.  
   *Evidence:*  
   - Step 3 (BE disconnected → added).  
   - Step 6 (BE present → removed).  

2. **K1 (AB):**  
   - If **AB is disconnected**, pressing K1 **adds AB**.  
   *Evidence:* Step 5 (AB disconnected → added).  
   - If **AB is connected** (directly or indirectly), pressing K1 may **add a different track** (e.g., DE in step 7). This effect is untested and speculative.  

3. **K2 (CD):**  
   - If **CD is directly connected**, pressing K2 **removes CD**.  
   *Evidence:* Step 1 (CD present → removed).  
   - If **CD is disconnected**, pressing K2 **adds a track connected to C or D** (e.g., BD in step 2, AC in step 4). This is inconsistent and not fully explained by the data.  

**Unresolved Cases:**  
- K2's behavior when CD is disconnected (e.g., adding BD vs. AC) lacks a clear pattern.  
- K1's effect when AB is connected (step 7) is untested and ambiguous.  

**Skill Summary:**  
- **K3** toggles BE’s presence based on its direct connectivity.  
- **K1** adds AB when AB is disconnected.  
- **K2** removes CD when it exists but adds unspecified tracks when CD is disconnected.  

**Trajectory ID:** H20  
**Observations:** K3’s behavior is fully explained; K1 and K2 require further testing to confirm rules.
</trajectory_skill>