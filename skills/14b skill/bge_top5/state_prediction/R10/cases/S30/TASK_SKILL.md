<trajectory_skill id="H02">


### Provisional Skill

**Button K1:**
- **If A and B are disconnected** (no direct track), **add AB**.  
  *Evidence*: Trajectory H02, Step 1: `before` had no AB, `after` added AB.  
- **If A and B are directly connected** (AB exists), **remove AE**.  
  *Evidence*: Trajectory H02, Step 4: `before` had AB and AE; `after` removed AE.  

**Button K3:**
- **If B and E are disconnected** (no direct track), **add BE**.  
  *Evidence*: Trajectory H02, Step 2: `before` had no BE, `after` added BE.  
- **If B and E are directly connected** (BE exists), **add AC**.  
  *Evidence*: Trajectory H02, Step 3: `before` had BE; `after` added AC.  

**Unresolved Cases:**  
- The rule for K3 when B and E are directly connected (adding AC) is based on a single observation. Further evidence is needed to confirm this is a consistent rule.  
- No evidence for K3 when B and E are indirectly connected (other than adding BE).  

**Applicability:**  
- These rules apply to the specific inspection pairs and relationships observed in this trajectory.  
- The same action (e.g., K1) can have different effects depending on the pre-press relationship of its inspection pair.  

**Trajectory ID:** H02  
**Observations:**  
- K1 toggles between adding AB (disconnected) and removing AE (direct).  
- K3 adds BE (disconnected) or AC (direct), but the latter requires further validation.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Button Actions

**Observed Rules:**

1. **K2 (CD) when relationship is *direct* (CD present):**  
   - **Effect:** Removes the CD track.  
   - **Evidence:** Step 2 of trajectory H03 (before: CD present → after: CD removed).  

2. **K1 (AB) when relationship is *disconnected* (no path between A and B):**  
   - **Effect:** Adds the AB track.  
   - **Evidence:** Step 4 of trajectory H03 (before: no AB → after: AB added).  

3. **K3 (BE) when relationship is *indirect* (B and E connected via A):**  
   - **Effect:** Adds the BE track.  
   - **Evidence:** Step 5 of trajectory H03 (before: BE absent but A-B and A-E present → after: BE added).  

**Unresolved Cases:**

- **K2 (CD) when relationship is *indirect* or *disconnected*:**  
  - **Untested:** No consistent pattern observed (e.g., step 3 removes DE; step 6 adds BC).  
  - **Possibility:** Edits may target unrelated tracks or depend on other factors.  

- **K3 (BE) when relationship is *disconnected* (e.g., step 1):**  
  - **Untested:** Removes AD (unrelated to BE), but no other instances to confirm this behavior.  

- **K1 (AB) when relationship is *direct* (AB present):**  
  - **Untested:** Step 7 removes AC (unrelated to AB), but this may be a coincidental or context-dependent edit.  

**Conclusion:**  
The rules for **K2 (CD)** and **K1 (AB)** are supported by direct observations. Other cases require further evidence to confirm or refute.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance

**Observations from Trajectory H10:**

- **K1 (AB):**  
  - When the relationship between A and B is **disconnected** (no direct track), pressing K1 **adds AB** (Step 3).  
  - When the relationship is **direct** (AB present), pressing K1 **removes AE** (Step 4).  
  - *Inconsistency:* The effect on AE (unrelated to AB) suggests the rule is not fully determined.  

- **K2 (CD):**  
  - When the relationship between C and D is **indirect** (connected via A), pressing K2 **removes DE** (Step 1).  
  - *Unresolved:* No clear rule for target track (DE is not part of the inspection pair).  

- **K3 (BE):**  
  - When the relationship between B and E is **disconnected** (no direct track), pressing K3 **removes AD** (Step 2).  
  - *Unresolved:* AD is not part of the inspection pair (BE), so the rule is ambiguous.  

**Supported Rules:**  
- **K1 (AB):**  
  - If the inspection pair (AB) is **disconnected**, pressing K1 **adds AB**.  
  - If the inspection pair (AB) is **direct**, pressing K1 **removes a track** (possibly unrelated, e.g., AE in Step 4).  

**Unresolved Cases:**  
- **K2 (CD)** and **K3 (BE):** No consistent rule for target track when the inspection pair’s relationship is indirect/disconnected. The edits (removing DE/AD) are unrelated to the inspection pair.  

**Trajectory Evidence:**  
- H10 Step 3: K1 adds AB when AB is disconnected.  
- H10 Step 4: K1 removes AE when AB is direct.  
- H10 Step 1: K2 removes DE when CD is indirect.  
- H10 Step 2: K3 removes AD when BE is disconnected.  

**Conclusion:**  
The skill for K1 is partially supported (adds AB when disconnected), but K2 and K3 require further data to resolve their target tracks. The observed edits for K2 and K3 may depend on other factors not captured in this trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Button Action Rules for Track Map Edits

**Supported Rules:**

1. **K1 (AB):**
   - **If AB is disconnected:** Add the direct track **AB**.
   - **If AB is direct:** Remove the direct track **AB**.
   - *Evidence:*  
     - Trajectory H17, Step 2: K1 pressed when AB was disconnected (initial tracks: AE, BC, DE) → added AB.  
     - Trajectory H17, Step 5: K1 pressed when AB was direct (before: AB, BC, BE) → removed AB.

2. **K2 (CD):**
   - **If CD is disconnected:** Remove a track connected to **D** (e.g., DE).  
   - *Evidence:*  
     - Trajectory H17, Step 4: K2 pressed when CD was disconnected (initial tracks: AB, AE, BC, BE, DE) → removed DE.

3. **K3 (BE):**
   - **If BE is indirect:** Add the direct track **BE**.  
   - *Evidence:*  
     - Trajectory H17, Step 3: K3 pressed when BE was indirectly connected (via A) → added BE.  
   - **If BE is disconnected:** Remove a track connected to **A** (e.g., AD).  
     - *Evidence:* Trajectory H17, Step 1: K3 pressed when BE was disconnected → removed AD.  
   - **If BE is direct:** Add a track connected to **A** (e.g., AC).  
     - *Evidence:* Trajectory H17, Step 5: K3 pressed when BE was direct → added AC.  

**Unresolved Cases:**  
- K3's behavior when BE is direct (Step 5) introduces ambiguity. The addition of AC (not BE) contradicts a strict toggle rule. This may indicate a secondary dependency (e.g., adding a track connected to A) but requires further data to confirm.  

**Application:**  
Use these rules to predict edits based on the inspection pair's pre-press relationship. For K3, prioritize the "indirect → add BE" and "disconnected → remove A-connected track" rules, and treat direct BE cases as untested unless more evidence emerges.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance H20

**Supported Rules:**
- **K2 (CD):**  
  - *If the relationship between C and D is **direct** (track CD exists), pressing K2 **removes CD**.*  
    - Observed in Step 1: Initial state has CD → removed after K2 press.  
  - *If the relationship between C and D is **indirect** (connected via other stations), pressing K2 **removes a track from the indirect path**.*  
    - Observed in Step 2: C and D are connected via A/E → removed DE (part of the indirect path C-E-D).  

- **K3 (BE):**  
  - *If the relationship between B and E is **indirect** (connected via C), pressing K3 **adds BE**.*  
    - Observed in Step 6: B and E are connected via C → BE added after K3 press.  

**Unresolved Cases:**  
- **K2 (CD):** When the relationship is **disconnected** (no path between C and D), pressing K2 **adds BC** (Step 4). This may indicate a rule to connect to one of the inspection pair's stations, but requires further evidence.  
- **K3 (BE):** When the relationship is **disconnected** (no path between B and E), pressing K3 **removes AD** (Step 3). This action is unrelated to BE and remains untested.  
- **K1 (AB):** When the relationship is **indirect** (connected via C), pressing K1 **adds BD** (Step 5). This may suggest adding a track adjacent to B, but lacks additional examples.  

**Conclusion:**  
The most consistent rules are for **K2 (direct → remove CD)** and **K3 (indirect → add BE)**. Other cases require further observation to confirm or refute.  

**Trajectory Evidence:**  
- H20 Steps 1, 2, 4, 6 support the above rules.  
- Step 3 (K3 removing AD) and Step 5 (K1 adding BD) remain unresolved.
</trajectory_skill>