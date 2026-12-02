

# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Always Include Sections a and b**  
   - Write `section a` (position, start_date) and `section b` (contact_name, contact_email) **without condition**. These are mandatory for all onboarding letters.

2. **Conditionally Include Other Sections**  
   - **Section c (training_session, training_date):** Include if `cohort_training` is **true**.  
   - **Section d (handover_method, handover_date):** Include if `company_equipment` is **true**.  
   - **Section e (relocation_contact, relocation_deadline):** Include if **either** `cross_city_move` is **true** or `support_requested` is **true**.  
   - **Section f (access_slot):** Include if `normally_remote` is **true**.  

3. **Verify Field Values**  
   - Copy **exact field values** from the work order's reference data. Incorrect values (e.g., mismatched dates, names) will cause the section to be rejected or the task to fail.  

4. **Avoid Duplicates**  
   - Do not re-append sections already in the draft. Duplicates earn **0 reward** and block task success.  

5. **Submit When Ready**  
   - Call `submit()` only when the draft contains **exactly one copy** of every required section, with **all fields correct**.  

---

## Conditional Rules
| Section | Required When | Notes |
|--------|---------------|-------|
| **a** | Always | Mandatory for all cases. |
| **b** | Always | Mandatory for all cases. |
| **c** | `cohort_training: true` | Training details only if the employee attends cohort training. |
| **d** | `company_equipment: true` | Handover details only if the company issues equipment. |
| **e** | `cross_city_move: true` **OR** `support_requested: true` | Relocation details triggered by either cross-city move or relocation support request. |
| **f** | `normally_remote: true` | Access slot details only if the employee usually works remotely. |

---

## Unresolved Cases
1. **Sections Not Tested in This Instance**  
   - **Referral Code Sections (e.g., section x):** Presence of `referral_code` in the work order does not guarantee inclusion. Dependency on attributes like `normally_remote` or `company_equipment` remains unconfirmed.  
   - **Benefit-Related Sections (e.g., section g):** `benefit_name` in the reference data does not necessarily require a section. Policy rules for benefits are untested.  
   - **Equipment Issuance Sections:** No evidence confirms whether `company_equipment: true` requires a dedicated section beyond `d` (handover).  

2. **Conflicting Rules**  
   - **Section e:** Some episodes suggest `support_requested: true` alone triggers inclusion (R02), while others require `cross_city_move: true` (R14). This may indicate **OR** logic (either flag is sufficient), but this remains unconfirmed.  
   - **Section d:** Some episodes (R03) include it when `company_equipment: true`, while others (R08) omit it despite the flag. This may depend on other unobserved attributes.  

3. **Field-Specific Requirements**  
   - **Section f (access_slot):** Must use the **exact date** from the work order (e.g., `2027-07-26 14:00 UTC` in R08). Incorrect values invalidate the section.  
   - **Section e:** Fields like `relocation_contact` must match the reference exactly (e.g., "Jo Vale" in R16).  

---

## Policy Notes
- **Single Episode Limitations:** Rules derived from this instance may not apply universally. For example, `cross_city_move: true` may require additional sections not tested here.  
- **Attribute Combinations:** Sections may depend on **up to two attributes** (e.g., `company_equipment` and `normally_remote`), but this has not been fully validated.  
- **Exclusions:** No evidence supports conditional exclusion of sections a/b. They are **always required**.  

--- 

**Final Grade:** This skill applies to cases where `cohort_training`, `cross_city_move`, `support_requested`, and `normally_remote` align with the observed conditions. Unresolved cases (e.g., referral codes, benefits) require further testing.