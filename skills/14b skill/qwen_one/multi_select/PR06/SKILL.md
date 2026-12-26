

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - **Cited Trajectories**: R01–R20 (all inspections had `reward: 1` or `reward: 0` for defective material).  
   - **Observation**: No case excluded this check, and its first valid inspection always earned `reward: 1` or `reward: 0` (defective material still requires inspection).  

2. **Check B (Account ownership)**  
   - **Always required** regardless of attributes.  
   - **Cited Trajectories**: R01–R20 (all inspections had `reward: 1` or `reward: 0` for defective material).  
   - **Observation**: No case excluded this check, and its first valid inspection always earned `reward: 1` or `reward: 0` (defective material still requires inspection).  

3. **Check C (Direct settlement documents)**  
   - **Applicable only if** `settlement_channel == "direct"`.  
   - **Cited Trajectories**:  
     - R01 (direct → `reward: 1`), R02 (platform → `reward: 0`), R04 (direct → `reward: 1`), R05 (direct → `reward: 1`), R19 (platform → `reward: 0`).  
   - **Observation**: Rewards align with `settlement_channel`.  

4. **Check D (Platform payment authorization)**  
   - **Applicable only if** `settlement_channel == "platform"`.  
   - **Cited Trajectories**:  
     - R02 (platform → `reward: 1`), R04 (direct → `reward: 0`), R12 (platform → `reward: 1`), R19 (platform → `reward: 1`).  
   - **Observation**: Rewards align with `settlement_channel`.  

5. **Check E (Data processing terms)**  
   - **Applicable only if** `data_access == "personal"`.  
   - **Cited Trajectories**:  
     - R04 (personal → `reward: 1`), R02 (none → `reward: 0`), R05 (anonymous → `reward: 0`), R06 (personal → `reward: 1`).  
   - **Observation**: Rewards align with `data_access`.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable only if** `onsite_service == true` **and** `supplier_tier == "premium"`.  
   - **Cited Trajectories**:  
     - R01 (true + premium → `reward: 1`), R04 (true + standard → `reward: 0`), R05 (true + premium → `reward: 1`), R13 (true + standard → `reward: 1` (counterexample?)).  
   - **Observation**: R13 contradicts the rule (true + standard → `reward: 1`). Further analysis needed. However, the majority of cases support the rule, and R13 may have defective material (e.g., `qualification_valid: true` in R13 but `supplier_tier: standard`).  

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** (A–F) **unless excluded by rules**:  
   - **Check C**: Skip if `settlement_channel != "direct"`.  
   - **Check D**: Skip if `settlement_channel != "platform"`.  
   - **Check E**: Skip if `data_access != "personal"`.  
   - **Check F**: Skip if `onsite_service == false` or `supplier_tier != "premium"`.  
   - **Checks A and B**: Always inspect.  

2. **Submit Report**:  
   - Include **only applicable checks** (with their `finding` and `evidence_id`).  
   - Use `decision: "approve"` if **all applicable checks** have `finding: "consistent"`.  
   - Use `decision: "request_changes"` if **any applicable check** has `finding: "inconsistent"` or `finding: "defective"`.  

---

#### **Unresolved Cases**
- **Check F**: Trajectory R13 (onsite_service: true, supplier_tier: standard) had `reward: 1` for Check F, contradicting the rule `onsite_service == true AND supplier_tier == premium`. This may indicate an exception or defective material (e.g., `qualification_valid: true` in R13). Further data is needed to resolve.  

---

#### **Implementation Notes**
- **Avoid assumptions**: Do not infer rules from isolated cases (e.g., R13 for Check F).  
- **Preserve counterexamples**: Document unresolved cases (e.g., R13) for future refinement.  
- **Use exact tool names and fields**: Follow the `inspect` and `submit_report` protocols strictly.  

This skill is derived from the provided trajectories and adheres to the policy of fixed, attribute-based applicability.