---
name: multi-select-ol04-r07
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

#### **Established Rules from Observations (T26):**
1. **Section 'a' (Position/Start Date):**  
   - **Required** when `normally_remote` is **false** (employee works on-site).  
   - Observed in T26 (employee is not remote), and included in the draft.  
   - **Duplicate entries** (e.g., writing section 'a' twice) **invalidate the letter** (task failed despite correct fields).

2. **Section 'b' (Contact Info):**  
   - **Always required** (included in T26 draft, no flags contradict this).

3. **Section 'c' (Training Details):**  
   - **Required** when `cohort_training` is **true** (observed in T26).  
   - Correctly included in T26 draft.

4. **Section 'e' (Relocation Support):**  
   - **Required** when `support_requested` is **true** (observed in T26).  
   - Correctly included in T26 draft, but **not sufficient** to complete the letter.

5. **Section 'd' (Equipment Issuance):**  
   - **Required** when `company_equipment` is **true** (observed in T26).  
   - **Missing** in T26 draft (likely cause of task failure).  
   - Fields: `handover_method`, `handover_date`.

6. **Section 'f' (Benefits/Referral):**  
   - **Unrelated to flags** (e.g., `referral_code`, `benefit_name` present in reference data).  
   - **Not required** in T26 (no evidence of inclusion rules tied to flags).

---

#### **Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:**  
  - Whether `cross_city_move` (false in T26) affects sections unrelated to relocation (e.g., housing support).  
  - Whether `normally_remote` (false in T26) impacts sections beyond 'a' (e.g., remote-work policies).

- **Ruled Out:**  
  - **Section 'e'** is not excluded by `cross_city_move` being false (T26 included it due to `support_requested` being true).  
  - **Section 'd'** is not optional when `company_equipment` is true (T26 failed due to its absence).

---

#### **Unresolved Alternatives:**
- The policy may require **all sections** listed in the catalog, but the task only rewards sections **explicitly tied to flags**.  
- The failure in T26 suggests **missing sections** (e.g., 'd') are critical, but the policy does not clarify whether all sections are mandatory or conditionally required.  

**Citation:** T26's task failure despite correct sections 'a', 'b', 'c', 'e' indicates missing sections (e.g., 'd') are required under `company_equipment` = true.
