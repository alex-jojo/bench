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