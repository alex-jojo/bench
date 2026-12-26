<trajectory_skill id="H06">


### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H06:**

1. **V2 (B-C valve) in LOW (B < C):**  
   - **Change vector:** `[0, 0, 0, +1]`  
   - **Effect:** Increases **D** by 1.  
   - **Evidence:** Steps 1, 3, 4 (B < C, D increases by 1).

2. **V3 (C-D valve) in HIGH (C > D):**  
   - **Change vector:** `[0, -1, 0, +1]`  
   - **Effect:** Decreases **B** by 1, increases **D** by 1.  
   - **Evidence:** Step 2 (C=9 > D=7, B drops to 4, D rises to 8).

3. **V1 (A-B valve) in HIGH (A > B):**  
   - **Change vector:** `[+1, 0, -1, +1]`  
   - **Effect:** Increases **A** by 1, decreases **C** by 1, increases **D** by 1.  
   - **Evidence:** Step 5 (A=6 > B=4, A→7, C→8, D→11).

**Unresolved Cases:**  
- No data exists for other comparison cases (EQUAL, HIGH) for V1, V2, or V3.  
- No evidence for V2 in EQUAL (B=C) or HIGH (B > C) cases.  

**Application Guidance:**  
- Use observed vectors for **V2 (LOW)**, **V3 (HIGH)**, and **V1 (HIGH)**.  
- Avoid assuming rules for untested cases (e.g., V2 in HIGH, V1 in LOW).  

**Trajectory ID:** H06  
**Key Observations:**  
- D consistently increases in all steps, often tied to valve actions.  
- B decreases only when V3 is opened in HIGH (C > D).  
- C decreases only when V1 is opened in HIGH (A > B).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B comparison):** When A > B (HIGH), applying V1 increases A by 1, decreases C by 1, and increases D by 1. B remains unchanged.  
  *(Trajectory H08 steps 2 and 6 confirm this pattern.)*

- **V2 (B-C comparison):** When B < C (LOW), applying V2 increases D by 1. All other tanks remain unchanged.  
  *(Trajectory H08 steps 4 and 5 confirm this pattern.)*

- **V3 (C-D comparison):** When C < D (LOW), applying V3 increases A by 1, increases C by 1, and decreases D by 1. B remains unchanged.  
  *(Trajectory H08 steps 1 and 3 confirm this pattern.)*

**Unresolved Cases:**  
- No evidence exists for V1 in EQUAL or LOW cases, or for V2/V3 in HIGH or EQUAL cases.  
- The trajectory does not test scenarios where valve actions might fail (e.g., negative deltas leading to zeroing).  

**Applicability:**  
These rules apply strictly to the observed comparison cases in the provided trajectory. Other scenarios require further testing.  

**Citations:**  
- Trajectory H08 steps 1, 2, 3, 4, 5, 6.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H09:**

1. **V1 (A-B Valve):**  
   - **If A < B (LOW):** Increases B by 1.  
     *Evidence:* Steps 1, 3, 4 (e.g., `[4,8,8,4]` → `[4,9,8,4]` when A=4 < B=8).

2. **V2 (B-C Valve):**  
   - **If B > C (HIGH):** Decreases B by 1, increases C by 1.  
     *Evidence:* Step 2 (e.g., `[4,9,8,4]` → `[5,8,9,4]` when B=9 > C=8).  
   - **If B = C (EQUAL):** No change.  
     *Evidence:* Step 6 (e.g., `[5,10,10,5]` → `[5,10,10,5]` when B=10 = C=10).

3. **V3 (C-D Valve):**  
   - **If C > D (HIGH):** Decreases B by 1, increases D by 1.  
     *Evidence:* Steps 5, 7, 8 (e.g., `[5,10,9,4]` → `[5,9,9,5]` when C=9 > D=4).

**Unresolved Cases:**  
- **V1 when A > B (HIGH):** Not tested in H09.  
- **V2 when B < C (LOW):** Not tested in H09.  
- **V3 when C < D (LOW) or C = D (EQUAL):** Not tested in H09.

**Conclusion:**  
The observed rules for V1, V2, and V3 apply to their respective comparison cases (LOW/HIGH/EQUAL) based on H09. However, alternative explanations for untested scenarios remain possible.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
- **V1 (A-B valve):**  
  - When **A is LOW** (A < B), opening V1 increases B by 1.  
    *Evidence: Steps 2–4 (H13) show B increases by 1 each time A=2 < B=8/9/10/11.*  

- **V2 (B-C valve):**  
  - When **B and C are EQUAL** (B = C), opening V2 increases B and C by 1.  
    *Evidence: Step 1 (H13) transitions [2,7,7,2] → [2,8,8,2] (B=C=7 → B=C=8).*  
  - When **B is HIGH** (B > C), opening V2 increases A and C by 1, decreases B by 1.  
    *Evidence: Step 5 (H13) transitions [2,11,8,2] → [3,10,9,2] (B=11 > C=8 → A=3, B=10, C=9).*  

**Unresolved Cases:**  
- **V2 when B is LOW** (B < C): No observed evidence (trajectory never tests this scenario).  
- **V3 (C-D valve):** No actions involving V3 in this trajectory; rules for V3 are untested.  

**Applicability:**  
- The rules apply **only to the observed comparison cases** (V1: A< B; V2: B=C or B> C).  
- Other scenarios (e.g., V2 with B < C) remain unverified and may follow different rules.  

**Trajectory Reference:**  
- **H13** demonstrates these rules in steps 1–6, but the budget was exhausted before reaching the goal.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Delta `[+1, 0, -1, +1]` (observed in steps 3–5).  
   - **Unconfirmed Exception:** Step 7 shows `[+1, 0, 0, 0]` for V1 in HIGH case, which is an untested possibility.  

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** Delta `[+1, -1, +1, 0]` (observed in steps 2 and 6).  

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** Delta `[+1, 0, +1, -1]` (observed in steps 1 and 8).  

**Unresolved Cases:**  
- The inconsistency in step 7 (V1 HIGH case) does not contradict the rule but introduces an untested possibility. No evidence rules out alternative deltas for V1 in HIGH cases.  

**Trajectory Evidence:**  
- Steps 3–5 (V1 HIGH) and steps 2,6 (V2 HIGH) confirm consistent deltas.  
- Step 7 (V1 HIGH) shows a divergent delta, indicating the need for further testing.  

This skill applies to the given instance, leveraging observed patterns while acknowledging unresolved edge cases.
</trajectory_skill>