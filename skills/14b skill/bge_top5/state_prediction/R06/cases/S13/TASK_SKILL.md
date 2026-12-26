<trajectory_skill id="H01">


### Provisional Skill for Instance

**Rule:**  
- **K3 (BE):** When the relationship between B and E is *direct* (track exists), pressing K3 removes the BE track.  
- **K2 (CD):** When the relationship between C and D is *direct*, pressing K2 removes the CD track.  

**Observations from Trajectory H01:**  
- **Step 4:** Before state `["AD","BE","CD","CE","DE"]` (BE exists). Pressing K3 removes BE (direct → remove).  
- **Step 6:** Before state `["CD","CE","DE"]` (CD exists). Pressing K2 adds BC instead of removing CD (conflict with rule).  

**Unresolved Cases:**  
- **K2 (CD):** Inconsistent behavior. When CD is direct (step 6), it adds BC instead of removing CD. When CD is disconnected (step 2), it adds DE instead of adding CD.  
- **K1 (AB):** No consistent rule inferred. Pressing K1 when AB is disconnected (step 3) adds CD, not AB.  

**Conclusion:**  
The rule for **K3 (BE)** is confirmed (direct → remove). **K2 (CD)** and **K1 (AB)** require further data to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Button Press Effects

**Observed Rules:**

- **K1 (AB):**
  - **Disconnected (A-B):** Pressing K1 **adds AB** (e.g., step 4: initial tracks AE, DE; after adding AB).
  - **Direct (AB present):** Pressing K1 **removes a track connected to A** (e.g., step 6: removes AE when AB is present).

- **K3 (BE):**
  - **Direct (BE present):** Pressing K3 **removes BE** (e.g., step 7: removes BE to reach the goal).
  - **Disconnected (B-E):** Pressing K3 **removes a track connected to E** (e.g., step 3: removes AD, which connects A-D, a neighbor of E).

- **K2 (CD):**
  - **Indirect (C-D connected via A):** Pressing K2 **removes a track connected to C** (e.g., step 1: removes AC).
  - **Disconnected (C-D):** Pressing K2 **adds a track connected to D** (e.g., step 2: adds DE).

**Unresolved Cases:**
- K2's behavior when relationship is **direct (CD present)** is untested in this trajectory.
- K1's removal of non-AB tracks (e.g., AE) when AB is present lacks a clear general rule (e.g., step 6).

**Trajectory Evidence:**
- **H07** confirms K1 adds AB when disconnected (step 4) and removes AE when AB is direct (step 6).
- **H07** confirms K3 removes BE when direct (step 7) and removes AD when B-E are disconnected (step 3).
- **H07** confirms K2 removes AC when C-D are indirect (step 1) and adds DE when C-D are disconnected (step 2). 

**Conclusion:**  
This skill applies to the instance, but further testing is needed to confirm consistency, especially for untested cases like K2 with direct C-D relationships or K1's target track selection when AB is direct.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill

**Rule for K3 (BE):**  
When the relationship between B and E is *indirect* (no direct track, but connected via other stations), pressing **K3** adds the direct track **BE**.  

**Observations from Trajectory H10:**  
- In step 5, the relationship between B and E was indirect (connected via C and D). Pressing **K3** added **BE**, confirming the rule.  
- No evidence contradicts this rule in the provided trajectory.  

**Unresolved Cases:**  
- Rules for **K1 (AB)** and **K2 (CD)** are ambiguous. For example:  
  - Pressing **K2** in step 1 removed **AC** (unrelated to CD), while in step 2 added **DE** (also unrelated to CD).  
  - Pressing **K1** in step 3 added **CD** (unrelated to AB).  
- These actions may depend on other factors (e.g., track connectivity, budget constraints) not captured by the inspection pair's relationship alone.  

**Conclusion:**  
The only confirmed rule is for **K3 (BE)**. Further data is needed to determine rules for **K1** and **K2**.  

```markdown
**Skill:**  
- If the inspection pair for K3 (BE) is *indirect*, pressing K3 adds BE.  
- Rules for K1 and K2 remain untested in this trajectory.  
```
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Button Actions

**Observed Rules from Trajectory H15:**

1. **K1 (AB):**
   - **Disconnected AB:** Add track **AB** (Step 2: Before: no AB; After: AB added).
   - **Direct AB:** Remove a track connected to **A** or **B** (Step 4: AE removed, connected to A).

2. **K3 (BE):**
   - **Indirect BE:** Add track **BE** (Step 3: Before: BE absent but A-E connected; After: BE added).
   - **Disconnected BE:** Remove a track connected to **E** (Step 1: AD removed, indirectly connected to E via D-DE).

**Supported Rules:**
- **K1** toggles between adding AB (if disconnected) or removing a connected track (if direct).
- **K3** adds BE (if indirect) or removes a track connected to E (if disconnected).

**Unresolved Cases:**
- The exact track removed when **K3** acts on disconnected BE is untested (only AD removed in Step 1).
- **K1** removing a track connected to A/B may vary depending on the map state (e.g., AE removed in Step 4, but other tracks like AC or AB could be targeted in other scenarios).

**Trajectory Evidence:**
- **H15 Steps 2 & 3** confirm **K1** adds AB (disconnected) and **K3** adds BE (indirect).
- **H15 Steps 1 & 4** show **K3** removes AD (E-connected) and **K1** removes AE (A-connected) when relationships are disconnected/direct, respectively.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for H16:**

- **K1** adds **AB** when AB is disconnected (step 2: `before` had no AB, `after` added it). When AB is direct (step 4: `before` had AB), it removes **AE** (unrelated to AB, but observed in step 4).  
- **K2** adds **BC** when CD is direct (step 3: CD was present, and BC was added).  
- **K3** removes **AD** when BE is disconnected (step 1: BE had no path, AD removed). When BE is indirect (step 5: BE connected via BC-CE), it adds **BE**.  

**Unresolved:**  
- K1’s removal of AE when AB is direct lacks a clear connection to the inspection pair AB.  
- K3’s target track (AD) during BE disconnection is unrelated to BE, suggesting potential variability in target selection.  

**Citations:**  
- Step 2: `before` `["AD","AE","CD","CE"]` → `after` `["AE","CD","CE"]` (K3 removed AD).  
- Step 5: `before` `["AB","BC","CD","CE"]` → `after` `["AB","BC","BE","CD","CE"]` (K3 added BE).
</trajectory_skill>