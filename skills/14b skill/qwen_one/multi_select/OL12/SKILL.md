

### Reusable Skill for Onboarding Letter Preparation

#### **Rules for Section Inclusion**
1. **Section a (Position & Start Date)**  
   - **Always required**.  
   - *Evidence*: All successful attempts (e.g., R03, R07, R19) include section `a`.  

2. **Section b (Contact Info)**  
   - **Always required**.  
   - *Evidence*: All successful attempts (e.g., R03, R07, R19) include section `b`.  

3. **Section c (Training Session & Date)**  
   - **Required if `cohort_training` is true**.  
   - *Evidence*: R03 (cohort_training: true) includes `c`, while R07 (cohort_training: false) excludes it.  

4. **Section e (Relocation Contact & Deadline)**  
   - **Required if `support_requested` is true**.  
   - *Evidence*: R01, R03, R07 (all with `support_requested`: true) include `e`, while R18 (support_requested: false) excludes it.  

5. **Section f (Access Slot)**  
   - **Always required**.  
   - *Evidence*: Most successful attempts (e.g., R03, R07, R19) include `f`. R01 (unsuccessful) excluded it, leading to failure.  

6. **Section d (Handover Method & Date)**  
   - **Required if `company_equipment` is true**.  
   - *Evidence*: R03, R07, R19 (company_equipment: true) include `d`.  
   - *Unresolved*: R15 (company_equipment: false, cross_city_move: true) includes `d`, while R18 (cross_city_move: true, company_equipment: false) excludes it.  

7. **Sections x/y (Referral Code, Benefit Name)**  
   - **Never required**.  
   - *Evidence*: Successful attempts (e.g., R03, R07) exclude these. Attempts that include them (e.g., R02, R06) fail or are incomplete.  

---

#### **Unresolved Alternatives**
- **Section d**: Could also be required if `cross_city_move` is true (R15), but R18 (cross_city_move: true) excludes it.  
- **Section f**: May be optional if `normally_remote` is true (R01 excluded it but failed), but this is unconfirmed.  

---

#### **Application**
- Write sections `a` and `b` always.  
- Include `c` if `cohort_training` is true.  
- Include `e` if `support_requested` is true.  
- Include `f` always.  
- Include `d` if `company_equipment` is true (or investigate `cross_city_move` if ambiguous).  
- Exclude `x` and `y`.  

*Note: Counterexamples (e.g., R15, R18) highlight potential edge cases requiring further clarification.*