---
name: multi-select-pr11-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R17**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R17, `onsite_service: true` triggered the inspection of Check F, which was marked as applicable (`reward: 1`). The finding was "consistent" with valid employer and credential data.  
   - **Unresolved**: No evidence of inapplicability when `onsite_service: false`.  

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** (not tested here).  
   - **Observation**: In R17, `data_access: anonymous` still required Check E (reward: 1). The finding was "consistent" with all terms present.  
   - **Unresolved**: Unclear if `data_access: none` would exclude this check.  

3. **Check B (Account Ownership)**  
   - **Applies when**: Unknown (no attributes explicitly tied to this check in the public data).  
   - **Observation**: Inspected in R17 with `reward: 1`, but the public attributes (`supplier_name`, `settlement_region`, etc.) do not directly map to this check’s logic.  
   - **Unresolved**: No attributes clearly trigger this check.  

4. **Check A (Entity Identity)**  
   - **Applies when**: Unknown (no attributes explicitly tied to this check in the public data).  
   - **Observation**: Inspected in R17 with `reward: 1`, but the public attributes do not directly map to this check’s logic.  
   - **Unresolved**: No attributes clearly trigger this check.  

5. **Checks C and D (Direct Settlement Documents, Platform Payment Authorization)**  
   - **Applies when**: Unknown.  
   - **Observation**: Not inspected in R17.  
   - **Unresolved**: No evidence to determine conditions for applicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check E** regardless of `data_access` (requires further testing to confirm dependency).  
3. **Inspect Checks A and B** (no attribute-based conditions observed; always required?).  
4. **Skip Checks C and D** unless evidence shows dependency on `settlement_channel` or `settlement_region`.  

---

#### **Report Submission**
Include all applicable checks from above, using findings and evidence IDs from inspections. If any check returns a defective finding (e.g., "inconsistent"), submit `request_changes`. Otherwise, approve.  

**Example Report for R17**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  

**Unresolved Cases**:  
- Rules for Checks A, B, C, D require additional trajectories to confirm dependencies on public attributes.  
- `data_access: none` may exclude Check E (untested).  
- `settlement_channel: direct` may trigger Check C (untested).  

**Citations**:  
- Trajectory R17, steps 1–5 (all checks A, B, E, F rewarded with `1`).  
- No evidence for inapplicability of Checks A/B/C/D.
