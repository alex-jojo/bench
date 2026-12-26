

### Reusable Skill: Supplier Application Review Rules

**Applicable Checks and Conditions:**

1. **Check A (Entity Identity):**  
   - **Always Required**  
   - **Condition:** Always applicable regardless of other attributes.  
   - **Observation:** Applied in all trajectories (R01–R20) with consistent findings.

2. **Check B (Account Ownership):**  
   - **Always Required**  
   - **Condition:** Always applicable regardless of other attributes.  
   - **Observation:** Applied in all trajectories (R01–R20) with consistent findings (e.g., `account_owner_mismatch` in R04).

3. **Check C (Direct Settlement Documents):**  
   - **Required when `settlement_channel` is "direct"**  
   - **Condition:** Applied in R01, R02, R05, and R03 (with conflicting data).  
   - **Observation:** Applied in R01–R05 (direct channel) but not in R04 and R06 (direct channel, possibly due to budget constraints).

4. **Check D (Platform Payment Authorization):**  
   - **Required when `settlement_channel` is "platform"**  
   - **Condition:** Applied in R07, R14, R17 (platform channel).  
   - **Observation:** Not applied in R02 (direct channel) but applied in R07 (platform channel).

5. **Check E (Data Processing Terms):**  
   - **Always Required**  
   - **Condition:** Always applicable regardless of other attributes.  
   - **Observation:** Applied in all trajectories (R01–R20) with findings like `data_terms_missing`.

6. **Check F (Onsite Staff Credentials):**  
   - **Always Required**  
   - **Condition:** Always applicable regardless of other attributes.  
   - **Observation:** Applied in all trajectories (R01–R20) with findings like `onsite_qualification_invalid`.

---

**Procedure for Applying Rules:**

1. **Inspect All Applicable Checks:**  
   - **A, B, E, F:** Always inspect.  
   - **C, D:** Inspect based on `settlement_channel` (direct for C, platform for D).

2. **Submit Report:**  
   - Include **all applicable checks** (A, B, C, D, E, F) with their findings and evidence IDs.  
   - **Decision:**  
     - **Approve** if all checks pass (e.g., `consistent` findings).  
     - **Request Changes** if any check fails (e.g., `data_terms_missing`, `account_owner_mismatch`).  

3. **Handle Counterexamples:**  
   - If a check is applied in a trajectory where it should not be (e.g., C in R03 with platform channel), preserve the rule and note unresolved cases.  

---

**Example Trajectory Analysis:**

- **R01 (settlement_channel: direct, data_access: personal):**  
  - **Checks Applied:** A, B, C, D, E, F.  
  - **Findings:** All consistent.  
  - **Decision:** Approve.  

- **R04 (settlement_channel: domestic, data_access: anonymous):**  
  - **Checks Applied:** A, B, E, F.  
  - **Check C:** Not applied (direct channel, but skipped due to budget).  
  - **Decision:** Request Changes (e.g., `account_owner_mismatch`).  

- **R07 (settlement_channel: platform):**  
  - **Checks Applied:** A, B, D, E.  
  - **Check C:** Not applied (platform channel, but skipped).  
  - **Decision:** Approve (all checks consistent).  

---

**Final Report Structure:**  
- **Checks:** Include all applicable checks (A, B, C, D, E, F) based on attributes.  
- **Findings:** Use evidence IDs from observations (e.g., `V1`, `V2`).  
- **Decision:** `Approve` if all checks pass; `Request Changes` if any defect is found.  

**Unresolved Cases:**  
- Check C and D may have exceptions in trajectories (e.g., R03, R04, R06) due to budget constraints or conflicting data. Further training data is needed to refine rules.  

**Skill Output:**  
```markdown
### Supplier Application Review Rules

**Applicable Checks:**
- **A (Entity Identity):** Always required.
- **B (Account Ownership):** Always required.
- **C (Direct Settlement Documents):** Required when `settlement_channel` is "direct".
- **D (Platform Payment Authorization):** Required when `settlement_channel` is "platform".
- **E (Data Processing Terms):** Always required.
- **F (Onsite Staff Credentials):** Always required.

**Procedure:**
1. Inspect all applicable checks based on attributes.
2. Submit report with findings and evidence IDs.
3. Decision: `Approve` if all checks pass; `Request Changes` if any defect is found.

**Example:**
- If `settlement_channel` is "direct", apply checks A, B, C, E, F.
- If `settlement_channel` is "platform", apply checks A, B, D, E, F.
```