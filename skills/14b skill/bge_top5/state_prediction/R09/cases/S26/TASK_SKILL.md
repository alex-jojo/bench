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