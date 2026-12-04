---
name: multi-select-pr06-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules from Observed Trajectory R12
**Trajectory ID:** R12  
**Application Attributes:**  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: none  
- `onsite_service`: false  
- `supplier_tier`: standard  

**Observed Applicable Checks:**  
- **Check A (Entity identity):** Applicable (reward 1).  
- **Check B (Account ownership):** Applicable (reward 1).  
- **Check D (Platform payment authorization):** Applicable (reward 1).  

---

#### Inferred Applicability Conditions
1. **Check D (Platform payment authorization):**  
   - **Triggered by:** `settlement_channel == "platform"`.  
   - **Evidence:** In R12, the check was applicable when the settlement channel was "platform" (observation step 3, reward 1).  
   - **Conclusion:** This check is **required when `settlement_channel` is "platform"**.  

2. **Check A (Entity identity):**  
   - **Observation:** Applicable in R12, but no attributes directly correlate (e.g., `data_access` is "none").  
   - **Unresolved:** No clear dependency on attributes. Could be **always required** or tied to attributes not observed (e.g., `supplier_tier`).  
   - **Alternative:** May depend on `data_access` (e.g., required when `data_access` is "personal" or "anonymous").  

3. **Check B (Account ownership):**  
   - **Observation:** Applicable in R12, but no attributes directly correlate (e.g., `supplier_tier` is "standard").  
   - **Unresolved:** No clear dependency on attributes. Could be **always required** or tied to `data_access` or `supplier_tier`.  

4. **Other Checks (C, E, F):**  
   - **Check C (Direct settlement documents):** Not inspected in R12. Likely **not required** when `settlement_channel` is "platform" (since "direct" would be the opposite).  
   - **Check E (Data processing terms):** Not inspected in R12. May depend on `data_access` (e.g., required when `data_access` is "personal" or "anonymous").  
   - **Check F (Onsite staff credentials):** Not inspected in R12. Likely **not required** when `onsite_service` is false.  

---

#### Procedure for Applying Rules
1. **Inspect Check D** if `settlement_channel` is "platform" (as in R12).  
2. **Inspect Checks A and B** if no attribute dependencies are evident (based on limited data).  
3. **Skip Checks C, E, F** unless attributes suggest applicability (e.g., `settlement_channel == "direct"` for C, `data_access != "none"` for E, `onsite_service == true` for F).  
4. **Submit Report:** Include findings for applicable checks (A, B, D in R12). Use `approve` if all findings are "consistent"; use `request_changes` if any finding is defective.  

---

#### Unresolved Cases
- **Check A and B:** No attribute dependencies confirmed due to limited data.  
- **Check E:** Unclear if required for `data_access == "none"` (as in R12).  
- **Check C and F:** No observations to confirm applicability.  

**Caveat:** A single trajectory cannot establish always/never rules. Further data is needed to refine dependencies.  

--- 

**Cited Observations:**  
- R12, steps 1–4 (checks A, B, D applied with rewards 1).  
- R12, application attributes (settlement_channel: "platform", data_access: "none").
