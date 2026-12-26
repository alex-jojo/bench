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

<trajectory_skill id="H05">


### Skill: K3 adds BE when BE is indirectly connected

**Supported Rules:**
- **K3 (BE) adds BE** when the relationship between B and E is **indirect**.  
  - Observed in trajectory **H05**, step 4: Before pressing K3, B and E are connected via **B-C-E** (indirect), and the action adds **BE** (the inspection pair's track). This aligns with the rule: *if the inspection pair is indirectly connected, add their direct track*.

**Unresolved Cases:**
- **K1 (AB)** and **K2 (CD)**: No consistent rule is established from this trajectory.  
  - Example: In step 2 of H05, K1 (AB) adds **CD** (not AB) when AB is indirectly connected. In step 1, K2 (CD) adds **DE** (not CD) when CD is disconnected. These actions do not follow a clear pattern tied to the inspection pair or their relationship.  
  - **Untested possibilities**: K1/K2 might toggle tracks unrelated to their inspection pairs, or their rules depend on other unobserved factors (e.g., proximity to the goal).  

**Evidence:**
- **H05**: Confirms K3 adds BE when BE is indirectly connected.  
- **No evidence** for K1/K2 rules in this trajectory.  

**Conclusion:**  
Use **K3** to add **BE** when B and E are indirectly connected. For K1/K2, further observations are needed to determine their rules.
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