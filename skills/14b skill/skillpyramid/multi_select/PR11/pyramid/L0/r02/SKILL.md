---
name: multi-select-pr11-r02
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Conditions and Applicability Rules**
Based on the single observed trajectory (R02), the following provisional rules are inferred for each check:

---

**A. Entity identity**  
- **Observation**: Applied (reward 1) when `applicant_name == credential_name` (both "S1").  
- **Unresolved**: No evidence links this check to any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Could be always required or conditional on name matching.  
- **Untested Possibility**: May apply only when names match, or always apply regardless of attributes.  

---

**B. Account ownership**  
- **Observation**: Applied (reward 1) when `applicant_entity_id == account_owner_entity_id` (both "U1").  
- **Unresolved**: No public attribute directly ties to this condition. Could be always required or conditional on entity ID matching.  
- **Untested Possibility**: May apply only when IDs match, or always apply.  

---

**C. Direct settlement documents**  
- **Observation**: Applied (reward 1) when `settlement_channel == "direct"`.  
- **Confirmed Rule**: **Applies if `settlement_channel` is "direct"**.  
- **Evidence**: The application had `settlement_channel: direct`, and the check was required.  

---

**D. Platform payment authorization**  
- **Observation**: **No inspection** in the trajectory.  
- **Unresolved**: No evidence of applicability. Could depend on `settlement_channel == "platform"` or other attributes.  
- **Untested Possibility**: May apply when `settlement_channel` is "platform".  

---

**E. Data processing terms**  
- **Observation**: Applied (reward 1) when `data_access == "anonymous"` and all required terms were present.  
- **Unresolved**: No public attribute explicitly links to this check. Could be always required or conditional on `data_access` being "personal" or "anonymous".  
- **Untested Possibility**: May apply only when `data_access` is not "none".  

---

**F. Onsite staff credentials**  
- **Observation**: Applied (reward 1) when `onsite_service == true`.  
- **Confirmed Rule**: **Applies if `onsite_service` is true**.  
- **Evidence**: The application had `onsite_service: true`, and the check was required.  

---

#### **Procedure for Applying Rules**
1. **Check C and F**:  
   - **Always apply** if `settlement_channel == "direct"` or `onsite_service == true`, respectively.  
2. **Check A, B, E**:  
   - **Inspect** if the observed conditions (name match, entity ID match, or data_access level) are present.  
   - **No automatic rule**; require inspection for each application.  
3. **Check D**:  
   - **Inspect** if `settlement_channel == "platform"` (untested in this example).  

#### **Reporting**
- Include **only checks with confirmed applicability** (C, F) and **inspections for A, B, E** based on observed conditions.  
- If any finding is defective (e.g., F's "onsite_qualification_invalid"), submit `request_changes`.  
- Use evidence IDs from inspections (e.g., `V1` for A, `V2` for F).  

#### **Limitations**
- Rules for A, B, D, and E are **untested** in this trajectory.  
- A single example cannot confirm always/never rules for A, B, or E.  

**Cited Trajectory**: R02 (application P1, steps 1–6).
