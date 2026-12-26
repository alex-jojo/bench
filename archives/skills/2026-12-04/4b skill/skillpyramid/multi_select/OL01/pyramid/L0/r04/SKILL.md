---
name: multi-select-ol01-r04
description: |
  **Established Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

### **Established Rules**  
1. **Training Section (c)** is required when `cohort_training` is true.  
   - **Evidence**: The work order has `cohort_training: true`, and the draft includes section `c` with correct values.  

2. **Contact Information Section (b)** is always required.  
   - **Evidence**: The draft includes section `b` with correct values (`contact_name` and `contact_email`).  

3. **Access Slot Section (f)** is required, but the date was incorrectly set.  
   - **Evidence**: The work order includes `access_slot: "2027-10-04 11:00 UTC"`, but the draft used `2028-07-17 14:00 UTC`.  

4. **Relocation Section (d)** is **required** based on `support_requested: true`, but it was **not included** in the draft.  
   - **Evidence**: The work order has `support_requested: true`, and the reference includes `relocation_contact` and `relocation_deadline`. However, the draft omitted section `d`, leading to an incomplete letter.  

### **Unresolved Alternatives**  
- **Relocation Section (d)**: The evidence rules out its inclusion in this case (not present in the draft), but the policy (based on `support_requested: true`) suggests it should be required. This discrepancy indicates a potential policy gap or an error in the draft’s execution.  

### **Alternative Explanations**  
- **Section f (access slot)**: The error in the date could be due to a misinterpretation of the `access_slot` attribute’s value, not a policy rule. The section itself is required, but the field value was incorrectly set.  

### **Key Takeaway**  
The draft successfully included sections `a`, `b`, and `c` (correctly), but missed section `d` (required due to `support_requested: true`) and incorrectly set section `f`. This highlights the need to ensure all sections required by policy are included, even if they are not explicitly listed in the draft.
