---
name: multi-select-pr12-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R06**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied in R06 even though `data_access` was "none" and `onsite_service` was false.  
   - *Untested*: No evidence of inapplicability in this case.  

2. **Check B (Account ownership)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied in R06 despite `data_access` being "none" and `supplier_tier` being "standard".  
   - *Untested*: No evidence of inapplicability in this case.  

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is "direct"**.  
   - *Observation*: Inapplicable in R06 (`settlement_channel` was "platform", reward = 0).  
   - *Untested*: No evidence for "platform" or other conditions.  

4. **Check D (Platform payment authorization)**  
   - **Possibly required if `settlement_channel` is "platform"** (untested).  
   - *Observation*: Not inspected in R06.  
   - *Unconfirmed*: No evidence for or against this condition.  

5. **Check E (Data processing terms)**  
   - **Required if `data_access` is "personal" or "anonymous"**.  
   - *Observation*: Not inspected in R06 (`data_access` was "none").  
   - *Unconfirmed*: No evidence for "none" or other conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is true**.  
   - *Observation*: Not inspected in R06 (`onsite_service` was false).  
   - *Unconfirmed*: No evidence for false or other conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the above rules.  
2. **Use `inspect()`** for each applicable check, noting findings and evidence IDs.  
3. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - Decision:  
     - `approve` if all findings are "consistent".  
     - `request_changes` if any finding is "defective" (e.g., "subject_identity_mismatch").  

---

#### **Unresolved Cases**
- **Check D, E, F**: No evidence from R06 to confirm or rule out conditions.  
- **Check A and B**: No evidence to confirm if they are always required.  
- **Check C**: Confirmed only for `settlement_channel` = "direct".  

---

#### **Example from R06**
- **Check A**: Applied (reward = 1) despite `data_access` = "none".  
- **Check B**: Applied (reward = 1) despite `data_access` = "none" and `supplier_tier` = "standard".  
- **Check C**: Not applied (reward = 0) due to `settlement_channel` = "platform".  

**Decision**: `request_changes` due to Check A's "subject_identity_mismatch" finding.  

---

#### **Notes**
- **Always/never rules**: Cannot be inferred from a single example.  
- **Alternative explanations**: For untested checks (D, E, F), consider additional attributes or policies.  
- **Material defects**: Do not invalidate applicability (e.g., Check A was applicable despite a defective finding).  

**Trajectory Reference**: R06 (steps 1–4).
