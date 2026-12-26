---
name: multi-select-ol11-r19
description: |
  Skill: Onboarding Letter Section Inclusion Rules
---

### Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules**  
1. **Always include sections a and b**:  
   - Section a (`position`, `start_date`) and section b (`contact_name`, `contact_email`) are always required, regardless of flags.  
   - *Evidence*: Trajectory R19 included these sections unconditionally.  

2. **Include section c if `cohort_training` is true**:  
   - Section c (`training_session`, `training_date`) is required when `cohort_training` is true.  
   - *Evidence*: R19 included section c because `cohort_training` was true.  

3. **Include sections d and e if `cross_city_move` is true**:  
   - Section d (`handover_method`, `handover_date`) and section e (`relocation_contact`, `relocation_deadline`) are required when `cross_city_move` is true.  
   - *Evidence*: R19 included both sections d and e because `cross_city_move` was true.  

4. **Include section f if `normally_remote` is true**:  
   - Section f (`access_slot`) is required when `normally_remote` is true.  
   - *Evidence*: R19 included section f because `normally_remote` was true.  

**Unresolved Alternatives**  
- **Section d and e dependency on `support_requested`**: The evidence does not clarify whether `support_requested` affects inclusion of sections d or e. In R19, `support_requested` was false but sections d and e were still included.  
- **Other flag combinations**: The rules apply to the observed case but do not rule out scenarios where other flag combinations (e.g., `cross_city_move` false) might require different sections.  

**Excluded Possibilities**  
- Sections are not required based on `company_equipment` or `support_requested` in this instance.  
- No evidence supports including sections beyond the five identified.  

**Applicability**  
This skill applies to work orders where the flags and reference data align with the observed conditions in R19. Adjustments may be needed for other flag combinations.
