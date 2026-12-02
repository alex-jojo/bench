

```markdown
# Onboarding Letter Section Inclusion Rules

## Application Procedure
1. **Initialize** an empty draft.
2. **Write sections** based on the following rules, ensuring each section is included **only once**.
3. **Submit** the draft when all required sections are included with correct fields.

## Conditional Rules
- **Always Required:**  
  - **Section a** (Position & Start Date) is always included.  
  - **Section b** (Contact Name & Email) is always included.  

- **Conditional Inclusion:**  
  - **Section c** (Training Session & Date): Required if `cohort_training` is **true**.  
  - **Section d** (Handover Method & Date): Required if `company_equipment` is **true**.  
  - **Section e** (Relocation Contact & Deadline): Required if **both** `cross_city_move` and `support_requested` are **true**.  
  - **Section f** (Access Slot): Required if `normally_remote` is **false**.  

## Unresolved Cases
- **Section c** may be excluded if `company_equipment` is **true** (e.g., R01) or required despite `company_equipment` being **true** (e.g., R04). No universal rule confirmed.  
- **Section d** may be excluded in cases where `company_equipment` is **true** (e.g., R01) or required when `company_equipment` is **true** (e.g., R04). Policy ambiguity remains.  
- **Section e** could be required if `support_requested` is **true** regardless of `cross_city_move` (untested).  
- **Section f** may depend on additional attributes (e.g., `company_equipment`) beyond `normally_remote` (untested).  

## Duplicate Handling
- **Avoid duplicates:** If a section is written more than once, the second write is invalid and does not earn reward. The draft remains unchanged.  

## Notes
- **Policy Limitation:** Each section is governed by **at most two attributes** (e.g., `cross_city_move` and `support_requested` for section e).  
- **Unconfirmed Dependencies:** Fields like `benefit_name` or `referral_code` may require additional conditions not tested in this instance.  

## Citation
- **Trajectory R01–R20** evidence confirms rules for sections a, b, c, d, e, f.  
- **Unresolved conflicts** are noted where multiple trajectories contradict each other (e.g., section c/d inclusion under `company_equipment` = true).  
```