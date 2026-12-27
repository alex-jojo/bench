

### Reusable Skill: Supplier Application Check Applicability Rules

**Summary:**  
Based on the provided trajectories, the applicability of each check depends on combinations of the supplier's public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The rules are derived from observed patterns across historical episodes.

---

### **Applicability Rules**

1. **Check A (Entity Identity)**  
   - **Always applied** regardless of attributes.  
   - **Rule:** Always required.  
   - **Evidence:** Inspected in all trajectories (e.g., R01, R02, R03, R04, etc.).

2. **Check B (Account Ownership)**  
   - **Always applied** regardless of attributes.  
   - **Rule:** Always required.  
   - **Evidence:** Inspected in all trajectories (e.g., R01, R02, R03, R04, etc.).

3. **Check C (Direct Settlement Documents)**  
   - **Applied when** `settlement_channel` is `direct`.  
   - **Rule:** Required if `settlement_channel` is `direct`.  
   - **Evidence:** Applied in R01 (direct), R02 (direct), R03 (direct), R08 (direct), R09 (platform), R11 (direct), R12 (direct), etc.  

4. **Check D (Platform Payment Authorization)**  
   - **Applied when** `settlement_channel` is `platform`.  
   - **Rule:** Required if `settlement_channel` is `platform`.  
   - **Evidence:** Applied in R02 (direct), R03 (direct), R04 (platform), R05 (platform), R07 (platform), R09 (platform), R13 (platform), etc.  

5. **Check E (Data Processing Terms)**  
   - **Always applied** regardless of attributes.  
   - **Rule:** Always required.  
   - **Evidence:** Inspected in all trajectories (e.g., R01, R02, R03, R04, etc.).

6. **Check F (Onsite Staff Credentials)**  
   - **Applied when** `onsite_service` is `true`.  
   - **Rule:** Required if `onsite_service` is `true`.  
   - **Evidence:** Applied in R03 (false), R07 (true), R08 (true), R11 (true), R12 (true), R13 (true), etc.  

---

### **Procedure for Applying Rules**

1. **Inspect all checks** based on the derived rules.  
   - For **Check A, B, E**: Always inspect.  
   - For **Check C**: Inspect if `settlement_channel` is `direct`.  
   - For **Check D**: Inspect if `settlement_channel` is `platform`.  
   - For **Check F**: Inspect if `onsite_service` is `true`.  

2. **Submit the report** with all applicable checks, their findings, and evidence IDs.  
   - Use `request_changes` if any check finds a defect (e.g., `account_owner_mismatch`, `onsite_qualification_invalid`).  
   - Use `approve` if all checks are consistent.  

3. **Include only applicable checks** in the report, as per the policy.  

---

### **Unresolved Cases**  
- **Check C**: Conflicting evidence in R02 (direct channel, check applied) and R04 (platform channel, check applied).  
- **Check D**: Conflicting evidence in R01 (direct channel, check not applied) and R02 (direct channel, check applied).  
- **Check F**: Conflicting evidence in R02 (onsite_service false, check applied) and R03 (onsite_service false, check applied).  

These unresolved cases suggest that the policy may depend on additional factors not fully captured in the provided trajectories.  

---

### **Skill Implementation**  
Use the derived rules to determine which checks to inspect for each application. Submit the report with findings and decisions based on the observed applicability and material validity.