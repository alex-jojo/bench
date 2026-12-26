

**Skill: Onboarding Letter Section Inclusion Based on Flags**  
**Rules:**  
1. **Section a** (Position & Start Date): Always included.  
2. **Section b** (Contact Name & Email): Always included.  
3. **Section c** (Training Session & Date): Included if `cohort_training` is true.  
4. **Section d** (Handover Method & Date): Included if `cross_city_move` is false.  
5. **Section e** (Relocation Contact & Deadline): Included if `support_requested` is true.  
6. **Section f** (Access Slot): Included if `normally_remote` is true.  

**Applicability:**  
- **Section c** is omitted when `cohort_training` is false (e.g., R03, R04).  
- **Section d** is omitted when `cross_city_move` is true (e.g., R05, R07).  
- **Section e** is omitted when `support_requested` is false (e.g., R01, R04).  
- **Section f** is omitted when `normally_remote` is false (e.g., R07, R16).  

**Unresolved Cases:**  
- **R05**: `normally_remote` is true, but `section f` is not included (task_success: false).  
- **R07**: `normally_remote` is false, but `section f` is omitted (consistent with rule).  

**Policy:**  
- Sections are included based on the above rules.  
- Extra sections (e.g., `section x` in R02) are excluded unless explicitly required.  
- Duplicate sections (e.g., `section a` in R07) are allowed but not rewarded if they appear after a correct first copy.  

**Example:**  
For a work order with `cohort_training: true`, `cross_city_move: false`, `support_requested: true`, and `normally_remote: true`, include **a, b, c, d, e, f**.  
For a work order with `cohort_training: false`, `cross_city_move: true`, `support_requested: false`, and `normally_remote: false`, include **a, b**.  

**Key Insight:**  
The inclusion of sections is determined by flag-based rules, with exceptions in cases where the task fails (e.g., R05) but the reference data explicitly includes the section. The skill prioritizes consistent flag-based logic over isolated errors.