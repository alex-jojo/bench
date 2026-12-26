---
name: multi-select-pr11-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Environment:** PR01_multi_v1  
**Policy Constraints:** Each check depends on **at most two** public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

---

#### **Check Applicability Rules**  
From **trajectory R12**, the following provisional rules are inferred:  

| **Check** | **Applicability Conditions** | **Evidence** |  
|----------|-----------------------------|--------------|  
| **A (Entity identity)** | `supplier_tier == "premium"` | Reward=1 in R12 (supplier_tier=premium). No other attributes observed. |  
| **B (Account ownership)** | `supplier_tier == "premium"` | Reward=1 in R12 (supplier_tier=premium). No other attributes observed. |  
| **C (Direct settlement documents)** | `settlement_channel == "direct"` | Reward=0 in R12 (settlement_channel=platform). Not applicable here. |  
| **D (Platform payment authorization)** | `settlement_channel == "platform" AND data_access != "personal"` | Reward=0 in R12 (settlement_channel=platform, data_access=personal). Not applicable here. |  
| **E (Data processing terms)** | `data_access == "personal"` | Reward=1 in R12 (data_access=personal). |  
| **F (Onsite staff credentials)** | `onsite_service == true AND supplier_tier == "premium"` | Reward=1 in R12 (onsite_service=true, supplier_tier=premium). |  

---

#### **Unresolved Cases**  
- **Check D** depends on `settlement_channel` and possibly `data_access`, but only one example exists. Cannot confirm if `data_access != "personal"` is required.  
- **Check A and B** may depend only on `supplier_tier`, but no examples with `supplier_tier == "standard"` exist to confirm exclusivity.  
- **Check C** is not triggered in R12 (settlement_channel=platform), but no example with `settlement_channel=direct` exists to confirm applicability.  

---

#### **Procedure for New Applications**  
1. **Inspect checks** based on the inferred rules:  
   - **A, B, E, F** if `supplier_tier == "premium"`.  
   - **E** if `data_access == "personal"`.  
   - **F** if `onsite_service == true`.  
   - **C** if `settlement_channel == "direct"`.  
   - **D** if `settlement_channel == "platform"` and `data_access != "personal"`.  

2. **Submit report** with:  
   - All applicable checks (finding and evidence ID from inspection).  
   - Decision: `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid` in R12).  

3. **Example from R12**:  
   - Applicable checks: **A, E, F** (reward=1).  
   - Defective finding in **F** triggered `request_changes`.  

---

#### **Notes**  
- **Reward=0** for a first successful inspection indicates **inapplicability** (e.g., check D in R12).  
- **Reward=1** confirms applicability (e.g., checks A, E, F in R12).  
- **Uninspected checks** are unobserved and cannot be ruled out.  

**Trajectory Reference:** R12 (step rewards and findings).
