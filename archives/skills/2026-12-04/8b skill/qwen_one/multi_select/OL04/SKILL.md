

### Reusable Skill for Onboarding Letter Preparation

**Rules for Section Inclusion:**

1. **Always Include:**  
   - **Section a** (Position & Start Date)  
   - **Section b** (Contact Name & Email)  

2. **Conditional Inclusion:**  
   - **Section c** (Training Session & Date) if `cohort_training` is **true**.  
   - **Section d** (Handover Method & Date) if `company_equipment` is **true**.  
   - **Section e** (Relocation Contact & Deadline) if `cross_city_move` is **true** **or** `support_requested` is **true**.  

3. **Unresolved Cases:**  
   - **Section f** (Access Slot) is included when `normally_remote` is **true** and `cross_city_move` is **false**, but this is **inconsistent** across examples (e.g., R01 and R05). Further analysis is needed to resolve this ambiguity.  

**Evidence & Observations:**  
- **Sections a & b** are always required (present in all successful and failed attempts).  
- **Section c** correlates with `cohort_training` (present in episodes where `cohort_training` is true).  
- **Section d** correlates with `company_equipment` (present when `company_equipment` is true).  
- **Section e** is included when either `cross_city_move` or `support_requested` is true (e.g., R01, R02, R04, R06).  
- **Section f** inclusion is inconsistent: present in some cases where `normally_remote` is true and `cross_city_move` is false (e.g., R05), but absent in others (e.g., R01).  

**Unresolved Alternatives:**  
- The rule for **Section f** remains unresolved due to conflicting examples. Further data or clarification is required to determine its exact conditions.  

**Example Application:**  
For an employee with `normally_remote` = true, `cross_city_move` = false, and `support_requested` = true:  
- Include sections a, b, e, and f (assuming the unresolved rule applies).  
- Exclude section f if the ambiguity persists.  

This skill ensures consistent inclusion of required sections based on clear flags while flagging unresolved cases for further review.