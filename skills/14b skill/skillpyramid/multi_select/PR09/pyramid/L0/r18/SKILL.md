---
name: multi-select-pr09-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R18** (application **P1**), the following rules are inferred for check applicability:

1. **Check A (Entity identity):**  
   - **Always required.**  
   - Observed in this case, though no attributes explicitly trigger it. No counterexamples provided.

2. **Check B (Account ownership):**  
   - **Required when supplier_tier is "premium".**  
   - Applied here for a **premium** tier application. No evidence for other tiers.

3. **Check C (Direct settlement documents):**  
   - **Required only if settlement_channel is "direct".**  
   - Not applied here (channel is "platform"), consistent with this rule.

4. **Check D (Platform payment authorization):**  
   - **Required if settlement_channel is "platform".**  
   - Not inspected in this case (channel is "platform"), suggesting a potential oversight.  
   - **Unresolved:** No evidence confirms whether this check is required for "platform" channels.

5. **Check E (Data processing terms):**  
   - **Required if data_access is "personal" or "anonymous".**  
   - Applied here for **data_access = "personal"**. No evidence for "none".

6. **Check F (Onsite staff credentials):**  
   - **Required if onsite_service is true.**  
   - Applied here for **onsite_service = true**. No counterexamples provided.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access = "personal"` and `onsite_service = true`, apply **Checks E and F**.

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `evidence_id` and `finding` in the report.

4. **Submit report** with all applicable checks:  
   - If **any** finding is **defective** (e.g., `onsite_qualification_invalid`), set `decision = "request_changes"`.  
   - Otherwise, set `decision = "approve"`.

---

#### **Unresolved Cases**
- **Check D** applicability for `settlement_channel = "platform"` is **unconfirmed**. No inspection in this trajectory.  
- **Check B** dependency on `supplier_tier` is inferred from one example; more data needed to confirm.  
- **Check A** has no apparent attribute dependency; always required per this case.

---

#### **Observations from R18**
- **Check F** found `onsite_qualification_invalid` despite being required (due to `onsite_service = true`).  
- **Check E** passed with `data_access = "personal"`.  
- **Check B** passed for `supplier_tier = "premium"`.  
- **Check A** passed with no attribute-based conditions.  

**Evidence IDs:**  
- A: `V1`, E: `V2`, B: `V3`, F: `V4`.  

**Decision:** `request_changes` due to Check F's defect.
