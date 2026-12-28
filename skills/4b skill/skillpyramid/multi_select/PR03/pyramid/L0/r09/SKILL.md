---
name: multi-select-pr03-r09
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the trajectory **R09** and the public attributes, the following rules govern check applicability:  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (reward = 1) and found consistent, regardless of attributes.  
- **Unresolved**: No evidence links this check to any attributes (e.g., `settlement_region`, `data_access`).  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: Inspected (reward = 1) and found consistent. No attribute dependency observed.  
- **Unresolved**: No explicit link to `supplier_tier` or other attributes in this case.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel = "platform"`.  
- **Evidence**: Inspected (reward = 1) and found consistent. The application’s `settlement_channel` is "platform".  
- **Untested Possibility**: Could apply to `settlement_region = "overseas"` (not tested in this trajectory).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service = true`.  
- **Evidence**: Inspected (reward = 0) and found consistent. The application’s `onsite_service = false`, so this check is **not applicable** here.  
- **Unresolved**: No evidence for `onsite_service = true` cases.  

---

#### **Checks C and E: Untested**  
- **Check C: Direct Settlement Documents**  
  - **Applicability**: Not tested in this trajectory. May depend on `settlement_region` and `settlement_channel`.  
  - **Unresolved**: No evidence to confirm or deny applicability.  

- **Check E: Data Processing Terms**  
  - **Applicability**: Not tested in this trajectory. May depend on `data_access`.  
  - **Unresolved**: No evidence to confirm or deny applicability.  

---

### Key Inferences  
- **Always Required**: Checks A and B are universally applicable, independent of attributes.  
- **Conditional**: Check D applies to `settlement_channel = "platform"`. Check F applies to `onsite_service = true`.  
- **Unresolved**: Checks C and E require further evidence to determine their conditions.  

### Reporting Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** based on the above rules.  
3. **Submit findings** with `evidence_id` and `finding` from successful inspections.  
4. **Decision**: Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

**Cited Trajectory**: R09 (Steps 1–5).  
**Unresolved Cases**: Checks C and E require additional evidence.
