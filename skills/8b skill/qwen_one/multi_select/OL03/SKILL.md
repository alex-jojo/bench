

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**  
1. **Always Include Sections:**  
   - **Section a** (Position & Start Date): Required in all cases.  
   - **Section b** (Contact Name & Email): Required in all cases.  
   - **Section d** (Handover Method & Date): Required in all cases.  
   - **Section f** (Access Slot): Required in all cases.  

2. **Conditional Inclusion:**  
   - **Section c** (Training Session & Date): Required **only if** `cohort_training` is `true`.  
   - **Section e** (Relocation Contact & Deadline): Required **if** `cross_city_move` or `support_requested` is `true`.  

3. **Unresolved Cases:**  
   - **Section x** (Referral Code): Not consistently required. Included in some episodes (e.g., R02, R06) but omitted in others (e.g., R09). No clear rule governs its inclusion.  

**Applicability:**  
- **Section a, b, d, f** are always required.  
- **Section c** is required when `cohort_training` is `true`.  
- **Section e** is required when `cross_city_move` or `support_requested` is `true`.  

**Unresolved Alternatives:**  
- **Section x** may be optional, but its inclusion depends on unspecified factors (e.g., referral_code presence in reference).  
- **Section e** might have exceptions (e.g., R09), where `cross_city_move` is `true` but section e was omitted.  

**Evidence:**  
- **Section e** is included in episodes where `cross_city_move` or `support_requested` is `true` (e.g., R01, R02, R05, R06).  
- **Section e** is omitted in R09 despite `cross_city_move` being `true`, suggesting possible exceptions.  
- **Section x** is included in some episodes (R02, R06) but not others (R09), indicating no clear rule.  

**Conclusion:**  
The skill ensures mandatory sections are always included, applies conditional rules for `cohort_training` and `cross_city_move/support_requested`, and flags unresolved cases for further analysis.