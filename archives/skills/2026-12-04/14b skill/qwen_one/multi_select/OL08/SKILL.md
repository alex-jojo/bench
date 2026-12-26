

### Reusable Skill for Onboarding Letter Preparation

**Inclusion Rules:**
1. **Section 'a' (Position & Start Date):** Always required.  
   - *Evidence:* Present in all successful drafts (e.g., R01, R03, R06, R08, etc.).  
   - *Counterexample:* None observed.

2. **Section 'b' (Contact Info):** Always required.  
   - *Evidence:* Consistently included in all successful cases (e.g., R01, R02, R03, R07, etc.).  
   - *Counterexample:* None observed.

3. **Section 'c' (Training Session & Date):** Required if `cohort_training` is **true**.  
   - *Evidence:* Included in R04 (cohort_training: true), R05 (true), R10 (true), R11 (true), R12 (true), R13 (true), R14 (true), R15 (true), R16 (true), R17 (true), R20 (true).  
   - *Counterexample:* R01 (cohort_training: false) excludes 'c'.

4. **Section 'e' (Relocation Contact & Deadline):** Required if **either** `cross_city_move` is **true** **or** `support_requested` is **true**.  
   - *Evidence:*  
     - `cross_city_move` true: R01, R02, R05, R08, R09, R11, R12, R13, R14, R19, R20.  
     - `support_requested` true: R02, R03, R04, R07, R08, R10, R13, R14, R15, R16, R18.  
   - *Counterexample:* R06 (cross_city_move: false, support_requested: false) excludes 'e'.

5. **Section 'd' (Handover Method & Date):** Unresolved.  
   - *Partial Evidence:* Included in R06 (company_equipment: true), R08 (true), R11 (company_equipment: false), R18 (true).  
   - *Ambiguity:* No clear dependency on flags (e.g., R03 excludes 'd' with company_equipment: true).  

6. **Section 'f' (Access Slot):** Unresolved.  
   - *Partial Evidence:* Included in R02 (normally_remote: true), R04 (false), R06 (true), R07 (true), R08 (false), R11 (false), R16 (true), R18 (true).  
   - *Ambiguity:* No clear dependency on flags (e.g., R01 excludes 'f' with normally_remote: false).

**Exclusion Rules:**
- **Sections 'd' and 'f':** Not required unless specific conditions are met (unresolved).  
- **Section 'x' (Referral Code):** Not required (e.g., R01, R03, R06, R08, etc. exclude it successfully).

**Unresolved Alternatives:**
- **Section 'd':** May depend on `company_equipment` and `handover_method`, but no consistent rule was identified.  
- **Section 'f':** May depend on `normally_remote` or `access_slot`, but no definitive pattern emerged.  

**Action Plan:**  
Always include sections **a** and **b**. Include **c** if `cohort_training` is true, and **e** if `cross_city_move` or `support_requested` is true. For **d** and **f**, verify with reference data or additional rules if available. Avoid including **x** unless explicitly required.