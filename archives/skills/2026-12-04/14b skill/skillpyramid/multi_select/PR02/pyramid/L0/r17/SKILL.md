---
name: multi-select-pr02-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
From **trajectory R17**, the following checks were applied and found applicable based on the observed attributes:

1. **Check D (Platform payment authorization)**  
   - **Condition**: `settlement_channel == "platform"`  
   - **Observation**: Applied in this case (`settlement_channel: "platform"`).  
   - **Evidence**: `inspect(D)` returned `reward: 1` with valid findings.  

2. **Check F (Onsite staff credentials)**  
   - **Condition**: `onsite_service == true`  
   - **Observation**: Applied here (`onsite_service: true`).  
   - **Evidence**: `inspect(F)` returned `reward: 1` with valid findings.  

---

#### **Unresolved Conditions**
The following checks were applied in this trajectory but their conditions remain unresolved due to limited data:

3. **Check A (Entity identity)**  
   - **Observed**: Applied in this case (`supplier_tier: "premium"`).  
   - **Uncertainty**: No clear attribute link (e.g., `supplier_tier` or others) is confirmed.  
   - **Possibility**: May be required for `supplier_tier == "premium"` or always required.  

4. **Check B (Account ownership)**  
   - **Observed**: Applied here (`data_access: "none"`).  
   - **Uncertainty**: No attribute (e.g., `data_access`, `supplier_tier`) is confirmed to trigger this check.  
   - **Possibility**: May be required regardless of attributes or tied to an unobserved condition.  

---

#### **Checks Not Applied in This Trajectory**
5. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not applied here (`settlement_channel: "platform"`).  
   - **Hypothesis**: Likely required when `settlement_channel == "direct"`.  

6. **Check E (Data processing terms)**  
   - **Unobserved**: Not applied here (`data_access: "none"`).  
   - **Hypothesis**: Likely required when `data_access != "none"` (e.g., "anonymous" or "personal").  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - **Always apply** checks D and F when their conditions (`settlement_channel == "platform"` or `onsite_service == true`) are met.  
   - **Test checks A and B** in new applications to determine their conditions (e.g., check if `supplier_tier` or `data_access` influences them).  

2. **Avoid applying checks C and E** unless their respective attributes (`settlement_channel == "direct"` or `data_access != "none"`) are present.  

3. **Submit report** with only applicable checks, findings, and evidence IDs. Use `approve` if all findings are consistent; `request_changes` if any defective findings are found.  

---

#### **Caveats**
- **Single-example limitations**: Rules for checks A, B, C, and E are not confirmed. Additional trajectories are needed to validate these conditions.  
- **No attribute-based rules for A/B**: Current data does not clarify their triggers.  
- **Reserve calls**: Ensure `submit_report` is called within the 12-call budget.  

**Cited Trajectory**: R17 (steps 1–5).
