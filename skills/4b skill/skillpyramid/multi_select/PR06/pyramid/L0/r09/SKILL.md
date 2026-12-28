---
name: multi-select-pr06-r09
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Determining Applicability of Supplier Review Checks**  
Based on the recorded trajectory (R09), the following rules govern the applicability of checks for the supplier application:

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observations**: The check was applied (rewarded 1) regardless of attributes. The finding was "consistent" (applicant name matched credential).  
- **Unresolved**: No evidence links applicability to attributes. However, the check was applied in this case, and the policy requires checks to depend on at most two attributes. This may be a fixed rule (always required) or tied to attributes not observed in this case.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is "standard"** and **settlement_region is "domestic"**.  
- **Observations**: Applied (rewarded 1) with a "account_owner_mismatch" finding. Attributes: supplier_tier = "standard", settlement_region = "domestic".  
- **Unresolved**: Could also apply when supplier_tier = "standard" alone (no evidence for this case).  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Observations**: Applied (rewarded 1) with "consistent" finding. Attributes: settlement_channel = "direct".  
- **Untested Possibility**: Could apply when settlement_channel = "direct" and settlement_region = "domestic" (no evidence for this case).  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "personal"**.  
- **Observations**: Applied (rewarded 1) with "consistent" finding. Attributes: data_access = "personal".  
- **Unresolved**: Could also apply when data_access = "personal" and supplier_tier = "standard" (no evidence for this case).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Not applicable in this case.  
- **Observations**: Not inspected (uninspected check). Attributes: onsite_service = "false".  
- **Untested Possibility**: May depend on **onsite_service** (e.g., required when onsite_service = "true").  

---

### **Policy Summary**  
- **Always Required**: Checks A (entity identity) and B (account ownership) in this case.  
- **Attribute-Dependent**: Checks C (settlement_channel), E (data_access), and F (onsite_service).  
- **Unresolved Cases**:  
  - Check B may apply when supplier_tier = "standard" regardless of settlement_region.  
  - Check F may apply when onsite_service = "true".  
  - Check A may apply based on supplier_tier and data_access (e.g., "standard" and "personal").  

### **Procedure for Application**  
1. **Inspect Checks**: Apply checks based on the above rules.  
2. **Submit Report**: Include only applicable checks, their findings, and evidence IDs. Use "request_changes" if any finding is defective (e.g., "account_owner_mismatch").  
3. **Preserve Alternatives**: Do not assume checks are always required unless explicitly tied to attributes.  

### **Citations**  
- Trajectory R09, Step 1: Check C applied (settlement_channel = "direct").  
- Trajectory R09, Step 2: Check B applied (supplier_tier = "standard", settlement_region = "domestic").  
- Trajectory R09, Step 3: Check E applied (data_access = "personal").  
- Trajectory R09, Step 4: Check A applied (no attribute link).  

This skill is derived from the single recorded instance and adheres to the policy that checks depend on at most two attributes. Unresolved cases require further evidence.
