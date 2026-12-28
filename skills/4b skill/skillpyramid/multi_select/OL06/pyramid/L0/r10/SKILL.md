---
name: multi-select-ol06-r10
description: |
  **Supported Rules**
---

**Provisional Skill: Onboarding Sections Based on Employee Attributes**  
The trajectory establishes the following rules and unresolved cases:  

### **Supported Rules**  
1. **Appointment (a)**: Required when an employee starts on a specific date (2027-08-02).  
2. **Equipment Handover (d)**: Required despite `company_equipment` being false, likely due to the employee’s cross-city move.  
3. **Relocation Support (e)**: Required when `cross_city_move` is true, even if `support_requested` is false (policy may prioritize relocation needs over requests).  
4. **Remote Access (f)**: Required when `normally_remote` is true.  
5. **Referral Award (x)**: Added without explicit fact linkage, suggesting policy allows it under unspecified conditions.  

### **Rules Rules Out**  
- **Training Schedule (c)**: Not added, despite `cohort_training` being true. The policy may exclude it if no explicit trigger (e.g., training-related fact) is present.  

### **Unresolved Alternatives**  
- **Training Schedule (c)**: Could be required if `cohort_training` is true, but the trajectory omits it, indicating policy ambiguity.  
- **Equipment Handover (d)**: May be unnecessary if `company_equipment` is false, but the trajectory includes it, suggesting policy prioritizes cross-city moves over equipment status.  

### **Key Observations**  
- The submission includes `a`, `d`, `e`, `f`, `x`, aligning with the employee’s cross-city move, remote work, and cohort training.  
- `c` and `d` are untested possibilities, as their inclusion depends on unresolved policy rules.  

**Conclusion**: The policy prioritizes cross-city moves and remote work, but its application to equipment and training remains ambiguous.
