---
name: multi-select-ol10-r07
description: |
  Provisional Skill: **Avoid Duplicate Sections and Ensure All Required Sections Are Included Once**
---

### Provisional Skill: **Avoid Duplicate Sections and Ensure All Required Sections Are Included Once**

#### **Observations from Trajectory R07:**
- **Sections Written:** `a`, `b`, `e`, `f` (with a duplicate `a`).  
- **Task Success:** `false` (due to duplicate `a` and possibly missing required sections).  
- **Flags in Work Order:**  
  - `cross_city_move: true` (relocation-related sections like `e` are included).  
  - `support_requested: true` (relocation support details in `e`).  
  - `normally_remote: true` (may imply remote work sections, but none were written).  
  - `company_equipment: false` (equipment sections likely excluded).  

#### **Inclusion Rules Established:**  
1. **Relocation Sections (e.g., `e`):** Required when `cross_city_move` and `support_requested` are both `true`.  
2. **Contact Information (e.g., `b`):** Always required for onboarding.  
3. **Access Slot (e.g., `f`):** Likely required for remote/onboarding logistics (linked to `normally_remote: true`).  

#### **Excluded Possibilities:**  
- **Company Equipment Sections:** Excluded when `company_equipment: false` (evidence: no equipment-related fields in the draft).  
- **Training Sections:** Excluded when `cohort_training: false` (no training-related fields in the draft).  

#### **Unresolved Alternatives:**  
- **Remote Work Sections:** Unclear if `normally_remote: true` requires additional sections (not addressed in this episode).  
- **Benefit Sections:** `benefit_name` exists in the reference but was not included in the draft (possible omission).  

#### **Critical Error in R07:**  
- **Duplicate Section `a`:** The second attempt to write `a` was invalid (reward `0`), and the submission failed despite correct fields. Duplicates disqualify the letter, even if all required sections are present.  

#### **Actionable Rule:**  
- **Write each required section exactly once** (no duplicates). Use the work order’s flags to determine required sections (e.g., `cross_city_move` → include `e`).  

#### **Citations:**  
- Trajectory `R07` shows duplicate `a` caused failure.  
- Flags `cross_city_move: true` and `support_requested: true` necessitate section `e`.  
- Missing `benefit_name` and potential remote work sections remain unresolved.
