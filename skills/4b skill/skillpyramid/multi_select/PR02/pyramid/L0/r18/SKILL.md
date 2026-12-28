---
name: multi-select-pr02-r18
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**: Always required.  
**Evidence**: The check was successfully applied (reward = 1) in the trajectory, with consistent findings. No attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly influence this check.  
**Unresolved**: The policy requires checks to depend on at most two attributes, but this check’s applicability is not tied to any specific attribute in the given example.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Always required.  
**Evidence**: The check was applied (reward = 1) in the trajectory, with consistent findings. The check’s applicability does not depend on the five public attributes (e.g., supplier_tier = "standard" in this case).  
**Unresolved**: The policy mandates checks depend on at most two attributes, but this check’s applicability is not tied to any specific attribute in the given example.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Required when **settlement_channel = "direct"**.  
**Evidence**: The check was applied (reward = 1) in the trajectory. The settlement_channel is "direct" in this case, and the check’s findings were consistent.  
**Untested Possibility**: Could the check apply when **settlement_channel = "platform"**? No evidence in this trajectory to confirm or deny.  
**Ruled Out**: Not required when **settlement_channel = "platform"** (no evidence in this case).  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Not tested in this trajectory.  
**Evidence**: No inspection or reward recorded for this check.  
**Unresolved**: Depends on **settlement_channel** (e.g., "platform") and possibly **settlement_region**. No data to infer rules.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Not tested in this trajectory.  
**Evidence**: No inspection or reward recorded for this check.  
**Unresolved**: Depends on **data_access** (e.g., "anonymous" or "personal"). No data to infer rules.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Not tested in this trajectory.  
**Evidence**: No inspection or reward recorded for this check.  
**Unresolved**: Depends on **onsite_service** (e.g., "true") and possibly **supplier_tier**. No data to infer rules.  

---

### **Policy Summary**  
- **Always Required**: Checks A and B (no attribute dependency in this case).  
- **Attribute-Dependent**: Check C (settlement_channel = "direct").  
- **Unresolved**: Checks D, E, F require further evidence from additional trajectories.  

### **Procedure for Submitting a Report**  
1. **Inspect all checks** (A–F) in any order, using `inspect(application_id, check_id)`.  
2. **Record findings and evidence IDs** from successful inspections.  
3. **Submit the report** with `submit_report(application_id, report)` using only applicable checks.  
4. **Decision**: "approve" if all applicable checks are consistent; "request_changes" if any check is defective.  

### **Citations**  
- **Trajectory R18**: Check A, B, and C were applied with consistent findings.  
- **Policy**: Each check depends on at most two of the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

This skill is based on the provided trajectory and the fixed review policy, with unresolved cases for checks D–F requiring further data.
