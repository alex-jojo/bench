---
name: multi-select-pr06-r05
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability**: Always required (independent of attributes).  
**Observations**:  
- Applied in trajectory `R05` (step 1).  
- Found a "subject_identity_mismatch" (defective material).  
- Reward: 1 (applies).  
**Unresolved**: No attribute links to this check.  

---

#### **Check C (Direct Settlement Documents)**  
**Applicability**: Required when `settlement_channel` is **direct**.  
**Observations**:  
- Applied in trajectory `R05` (step 2).  
- Found "consistent" (valid material).  
- Reward: 1 (applies).  
**Evidence**: `settlement_channel` is "direct" in the application.  

---

#### **Check B (Account Ownership)**  
**Applicability**: Required when `supplier_tier` is **premium**.  
**Observations**:  
- Applied in trajectory `R05` (step 4).  
- Found "consistent" (valid material).  
- Reward: 1 (applies).  
**Evidence**: `supplier_tier` is "premium" in the application.  

---

#### **Check F (Onsite Staff Credentials)**  
**Applicability**: Not required when `onsite_service` is **false**.  
**Observations**:  
- Applied in trajectory `R05` (step 3).  
- Found "consistent" (valid material).  
- Reward: 0 (does not apply).  
**Evidence**: `onsite_service` is "false" in the application.  

---

### Untested Possibility vs. Evidence-Ruled Out  
- **Untested**: Check D (Platform Payment Authorization) and Check E (Data Processing Terms) were not inspected in this trajectory.  
- **Ruled Out**: Check F is not required when `onsite_service` is false (evidence from `R05` step 3).  

---

### Final Report Procedure  
1. **Inspect all checks** based on the above rules.  
2. **Include only applicable checks** in the report.  
3. **Use findings and evidence IDs** from successful inspections.  
4. **Decide "approve" or "request_changes"** based on defects.  
5. **Submit the report** with `submit_report(application_id, report)` after completing all applicable checks.  

**Example**: For the given application, apply Checks A, B, C (as they match attributes) and exclude Check F (due to `onsite_service` being false). If any finding is defective (e.g., Check A), decide "request_changes".
