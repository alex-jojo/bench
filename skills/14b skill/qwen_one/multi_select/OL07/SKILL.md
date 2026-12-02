

### Reusable Skill for Onboarding Letter Preparation

**Rules for Section Inclusion:**

1. **Section a (Position & Start Date):**  
   - **Always required.**  
   - *Evidence:* All successful episodes (e.g., R01, R02, R03, R04, R06, R07, R10, etc.) included section `a`.

2. **Section b (Contact Information):**  
   - **Always required.**  
   - *Evidence:* All successful episodes (e.g., R01, R02, R03, R04, R06, R07, R10, etc.) included section `b`.

3. **Section c (Training Session & Date):**  
   - **Required if `cohort_training` is true.**  
   - *Evidence:* Episodes with `cohort_training: true` (e.g., R01, R02, R05, R10, R11, R14) included `c`. Episodes with `cohort_training: false` (e.g., R03, R04, R06, R07, R12, R13) omitted `c`.

4. **Section e (Relocation Contact & Deadline):**  
   - **Required if `support_requested` is true.**  
   - *Evidence:* Episodes with `support_requested: true` (e.g., R02, R03, R04, R06, R07, R11, R13, R15, R18) included `e`. Episodes with `support_requested: false` (e.g., R05, R07, R14, R16, R17, R19) omitted `e`.

5. **Section d (Handover Method & Date):**  
   - **Unresolved.**  
   - *Observations:* Inconsistent inclusion. Episodes with `cross_city_move: false` (e.g., R01, R02, R03, R08) sometimes included `d`, while others (e.g., R04, R10) omitted it. Episodes with `cross_city_move: true` (e.g., R05, R06, R11, R15) included `d` in some cases but not others. No clear dependency on flags.

6. **Section f (Access Slot):**  
   - **Unresolved.**  
   - *Observations:* Inconsistent inclusion. Episodes with `normally_remote: true` (e.g., R01, R02, R03, R04, R06, R11, R13, R15) included `f` in some cases but not others. Episodes with `normally_remote: false` (e.g., R10, R17, R20) sometimes included `f`. No clear dependency on flags.

---

**Unresolved Cases:**  
- **Section d and f** are inconsistently included across episodes, even when flags like `cross_city_move`, `normally_remote`, or `company_equipment` are consistent. This suggests either:  
  - Additional hidden rules (not captured by the five defined flags).  
  - A policy that requires these sections unconditionally, but errors in their inclusion (e.g., incorrect data) caused task failures (e.g., R05, R08, R12, R13, R16).  

**Action Plan:**  
- Always include sections `a`, `b`, `c` (if `cohort_training` is true), and `e` (if `support_requested` is true).  
- For sections `d` and `f`, include them **only if** the corresponding fields (`handover_method`, `access_slot`) are present in the work order's reference data. If uncertain, defer to the reference data explicitly.  

**Note:** If `d` or `f` are omitted in a successful episode (e.g., R04, R10), it may indicate that their inclusion is optional, but their presence is critical for task success when the fields exist.