---
name: multi-select-pr12-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R10)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: Inspected in R10 (step 2) with reward 1. The application had `settlement_channel: "platform"`, and the check was required.  
   - **Evidence**: `{"authorized_entity_id": "U1", "signature_verified": true}`.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: Inspected in R10 (step 3) with reward 1. The application had `data_access: "personal"`, and the check was required.  
   - **Evidence**: Terms included `purpose_limitation`, `access_control`, and `deletion`.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: Not inspected in R10 (application had `onsite_service: false`).  
   - **Unresolved**: No evidence of applicability here.  

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Not inspected in R10 (application had `settlement_channel: "platform"`).  
   - **Ruled out**: Not required for `settlement_channel: "platform"`.  

5. **Check A (Entity identity)**  
   - **Applies when**: ?  
   - **Observation**: Inspected in R10 (step 4) with reward 1. The application had `supplier_tier: "premium"`, but no direct attribute links to this check.  
   - **Unresolved**: No clear dependency on public attributes.  

6. **Check B (Account ownership)**  
   - **Applies when**: ?  
   - **Observation**: Inspected in R10 (step 1) with reward 1. The application had `supplier_tier: "premium"`, but no direct attribute links to this check.  
   - **Unresolved**: No clear dependency on public attributes.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on public attributes**:  
   - **Check D** → If `settlement_channel == "platform"`.  
   - **Check E** → If `data_access == "personal"`.  
   - **Check F** → If `onsite_service == true`.  
   - **Check C** → If `settlement_channel == "direct"`.  
   - **Check A/B** → No attribute-based rule inferred; inspect if required by policy (unresolved).  

2. **Submit report**:  
   - Include only applicable checks (e.g., D, E in R10).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., A’s `subject_identity_mismatch`), submit `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A/B**: No attribute-based rule inferred. May depend on `supplier_tier` (premium in R10) or other factors.  
- **Check C**: Not required for `settlement_channel: "platform"`; untested for `direct`.  
- **Check F**: Not required for `onsite_service: false`; untested for `true`.  

**Cite**: Trajectory R10, steps 1–5. No other data available for generalization.
