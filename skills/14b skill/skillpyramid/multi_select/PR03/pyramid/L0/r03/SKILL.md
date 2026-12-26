---
name: multi-select-pr03-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules (Based on Trajectory R03)**
1. **Check A (Entity Identity)**  
   - **Applies** when the applicant's name matches the credential name.  
   - Observed in this case: `applicant_name == credential_name` ("S1" == "S1").  
   - **No attributes explicitly tied** to this check in the current data.  

2. **Check B (Account Ownership)**  
   - **Applies** when the applicant's entity ID matches the account owner's entity ID.  
   - Observed in this case: `applicant_entity_id == account_owner_entity_id` ("U1" == "U1").  
   - **No attributes explicitly tied** to this check in the current data.  

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_region == "domestic"` and `settlement_channel == "direct"`.  
   - Observed reward: `0` for this combination.  

---

#### **Untested Possibilities**
- **Check C** may apply under other combinations, such as:  
  - `settlement_region == "overseas"` and `settlement_channel == "direct"`.  
  - `settlement_channel == "platform"` (not tested in this trajectory).  

- **Checks D–F** remain untested in this trajectory. Their conditions are unknown.  

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** from the set:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- No evidence here links checks A/B to any attributes (e.g., `data_access` or `supplier_tier`).  
- **No always/never rules** can be inferred from a single example.  

---

#### **Procedure for New Applications**
1. **Inspect checks A and B** for all applications (no attributes tied to them in this data).  
2. **Inspect check C** only if:  
   - `settlement_channel == "direct"` **and** `settlement_region != "domestic"` (tentative hypothesis).  
3. **Skip checks D–F** unless additional attributes (e.g., `data_access == "personal"`, `onsite_service == true`) are present.  
4. **Submit a report** with findings from applicable checks. If any finding is defective (e.g., inconsistent names), use `request_changes`.  

---

#### **Citations**
- Trajectory R03, steps 1–3:  
  - Check A: reward `1` (applies).  
  - Check B: reward `1` (applies).  
  - Check C: reward `0` (does not apply).  

No further evidence is available to refine these rules.
