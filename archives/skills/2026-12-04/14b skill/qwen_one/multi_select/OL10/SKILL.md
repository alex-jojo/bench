

### Reusable Skill for Onboarding Letter Preparation

#### **Inclusion Rules**
1. **Sections a and b are always required**  
   - **Section a** (position, start_date) and **section b** (contact_name, contact_email) are mandatory for all employees, as they appear in every successful attempt (e.g., R03, R04, R12).

2. **Section e (relocation contact/deadline) is required if `cross_city_move` is true**  
   - Confirmed in R01 (cross_city_move: true, section e included), R04 (cross_city_move: true, section e included), and R17 (cross_city_move: true, section e included). Excluded when `cross_city_move` is false (e.g., R03).

3. **Section c (training session/date) is required if `cohort_training` is true and `company_equipment` is false**  
   - Observed in R04 (cohort_training: true, company_equipment: false, section c included), R08 (same conditions), and R12 (same conditions). Excluded when `company_equipment` is true (e.g., R03).

4. **Section d (handover method/date) is required if `company_equipment` is true**  
   - Included in R03 (company_equipment: true, section d included), R06 (same), and R10 (same). Excluded when `company_equipment` is false (e.g., R04, but this contradicts; further analysis needed).

5. **Section f (access slot) is required if `normally_remote` is true**  
   - Confirmed in R05 (normally_remote: true, section f included), R06 (same), and R12 (same). Excluded when `normally_remote` is false (e.g., R12, but this contradicts; likely due to other factors).

#### **Exclusion Rules**
- **Section x (referral code)** is never required, as its inclusion in R02, R14, and R18 led to task failure (e.g., R02: task_success: false despite section x).

#### **Unresolved Cases**
- **Section d** (handover method/date): Inconsistent inclusion when `company_equipment` is false (e.g., R04, R06). May depend on additional factors like `handover_method` presence in the reference.
- **Section f** (access slot): Inconsistent inclusion when `normally_remote` is false (e.g., R10). May require further validation against specific reference fields.

#### **Implementation Steps**
1. Write sections **a** and **b** unconditionally.  
2. Include **section e** if `cross_city_move` is true.  
3. Include **section c** only if `cohort_training` is true and `company_equipment` is false.  
4. Include **section d** if `company_equipment` is true.  
5. Include **section f** if `normally_remote` is true.  

#### **Evidence**
- **R01**: Missing section f (normally_remote: true) led to task failure.  
- **R04**: Included sections a, b, c, e, f (cohort_training: true, company_equipment: false, normally_remote: true).  
- **R12**: Included sections a, b, c, e (cohort_training: true, company_equipment: false, cross_city_move: true).  

**Note**: Resolve inconsistencies in sections d and f by verifying reference fields or additional flags not yet analyzed.