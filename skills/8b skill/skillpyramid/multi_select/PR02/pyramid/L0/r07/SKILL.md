---
name: multi-select-pr02-r07
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

**Supported Rules for Check Applicability:**

1. **Check A (Entity Identity):**  
   - **Applicable if** `supplier_tier == "premium"`.  
   - **Evidence:** Trajectory R07, Step 1 (reward 1).  
   - **Unresolved:** No counterexamples in this dataset.  

2. **Check B (Account Ownership):**  
   - **Applicable if** `settlement_region == "domestic"`.  
   - **Evidence:** Trajectory R07, Step 2 (reward 1).  
   - **Unresolved:** No counterexamples in this dataset.  

3. **Check C (Direct Settlement Documents):**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Evidence:** Trajectory R07, Step 5 (reward 0, indicating inapplicability for `settlement_channel == "direct"`).  
   - **Unresolved:** No evidence for `settlement_channel == "platform"` in this dataset.  

4. **Check D (Platform Payment Authorization):**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Evidence:** Trajectory R07, Step 6 (reward 0, indicating inapplicability for `settlement_channel == "direct"`).  
   - **Unresolved:** No evidence for `settlement_channel == "platform"` in this dataset.  

5. **Check E (Data Processing Terms):**  
   - **Applicable if** `data_access == "personal"`.  
   - **Evidence:** Trajectory R07, Step 3 (reward 1).  
   - **Unresolved:** No counterexamples in this dataset.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable if** `onsite_service == true`.  
   - **Evidence:** Trajectory R07, Step 4 (reward 0, indicating inapplicability for `onsite_service == false`).  
   - **Unresolved:** No evidence for `onsite_service == true` in this dataset.  

---

**Key Observations:**  
- **Applicability is determined by attribute combinations**, not material validity. For example, Check E was applicable (`data_access == "personal"`) even though its finding was defective (`data_terms_missing`).  
- **Defective findings do not invalidate applicability** (e.g., Check E’s reward was 1 despite a defective finding).  
- **Zero rewards for checks** (e.g., Check C, D, F) indicate inapplicability for the observed attributes, but **no general rule** can be inferred without further data.  

**Procedure for New Applications:**  
1. Inspect checks based on the above rules.  
2. Submit a report with all applicable checks, their findings, and evidence IDs.  
3. Use `request_changes` if any applicable finding is defective; otherwise, approve.  

**Unresolved Cases:**  
- No evidence for `settlement_channel == "platform"` or `onsite_service == true` in this dataset.  
- No counterexamples to the current rules.  

**Citations:**  
- Trajectory R07, Steps 1–6.
