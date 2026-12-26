

# Onboarding Section Selection Skill

## Application Procedure
1. **Initialize draft** as empty.
2. **Add one section per turn** using `add_section(section)` based on the following rules.
3. **Submit** when the draft contains all required sections exactly once.

---

## Conditional Rules

### **Mandatory Sections**
- **`a` (Appointment)**: Always required for all onboarding tasks.  
- **`c` (Training schedule)**: Required if `cohort_training` is true.  
- **`e` (Relocation support)**: Required if **either** `support_requested` is true **or** `cross_city_move` is true.  
- **`f` (Remote access)**: Required if `normally_remote` is true.  

### **Conditional Inclusions**
- **`d` (Equipment handover)**: Required if `company_equipment` is true.  
- **`b` (Onboarding contact)**: Required if `cross_city_move` or `support_requested` is true.  

### **Exclusions**
- **`x` (Referral award)** and **`y` (Anniversary benefit)**: Excluded unless explicitly tied to facts not provided (e.g., referrals, anniversaries).  
- **`d` (Equipment handover)**: Excluded if `company_equipment` is false.  
- **`e` (Relocation support)**: Excluded if **both** `support_requested` and `cross_city_move` are false.  

---

## Unresolved Cases

### **Conflicting Policy Interpretations**
- **`e` (Relocation support)**:  
  - Some sources suggest it is required **only** if `support_requested` is true.  
  - Others indicate it is required **only** if `cross_city_move` is true.  
  - **Conflict**: No definitive rule resolves whether `support_requested` or `cross_city_move` takes precedence.  

- **`d` (Equipment handover)**:  
  - A trajectory added `d` when `company_equipment` was false, earning a reward. This may indicate an untested policy exception or misapplication.  

### **Unconfirmed Dependencies**
- **`b` (Onboarding contact)**:  
  - Required in some cases (e.g., `cross_city_move` or `support_requested` true), but not universally confirmed.  

- **`f` (Remote access)**:  
  - Some trajectories added `f` when `normally_remote` was false, earning no reward. No policy rule clarifies this.  

- **`x` (Referral award)** and **`y` (Anniversary benefit)**:  
  - Added in some trajectories with rewards, but no factual link exists in the provided policy.  

---

## Final Notes
- **Avoid adding** sections not tied to the five facts (`support_requested`, `cross_city_move`, `company_equipment`, `cohort_training`, `normally_remote`).  
- **Submit** only when the draft contains all required sections (e.g., `a`, `c`, `e`, `f`, `d`, `b` as applicable) **exactly once**.  
- **Unresolved cases** (e.g., `e`'s dependency on `support_requested` vs. `cross_city_move`) must be validated against additional examples.  

This skill balances observed patterns with policy ambiguity, ensuring compliance with the provided facts while preserving unresolved policy conflicts.