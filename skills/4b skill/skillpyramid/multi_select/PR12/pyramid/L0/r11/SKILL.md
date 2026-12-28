---
name: multi-select-pr12-r11
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observations**: Inspected and found consistent (reward 1). The check compares the applicant’s name with the credential, which matched in this case. No public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly influence this check.  
- **Unresolved**: The policy states checks depend on at most two attributes, but this check’s outcome does not align with any public attributes.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observations**: Inspected and found consistent (reward 1). The check compares entity IDs, which matched in this case. No public attributes influence this check.  
- **Unresolved**: The policy allows checks based on at most two attributes, but this check’s outcome does not correlate with any public attributes.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: **Untested**.  
- **Observations**: Not inspected in this trajectory. No evidence to determine its conditions.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: **Untested**.  
- **Observations**: Not inspected in this trajectory. No evidence to determine its conditions.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Observations**: Inspected and found consistent (reward 1). The application has `data_access: "personal"`, and the terms (purpose limitation, access control, deletion) were present.  
- **Ruled Out**: Not required when `data_access` is **anonymous** or **none** (untested).  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Observations**: Inspected and found invalid (reward 1). The application has `onsite_service: true`, but the credential was invalid.  
- **Ruled Out**: Not required when `onsite_service` is **false** (untested).  

---

### Key Inferences  
- **Always Required**: Checks A and B (entity identity and account ownership) are consistently applied regardless of public attributes.  
- **Conditional**: Checks E and F depend on `data_access` and `onsite_service`, respectively.  
- **Unresolved**: Checks C and D lack evidence in this trajectory.  

### Reporting Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Submit findings** only for checks with valid evidence (e.g., Check E when `data_access` is personal, Check F when `onsite_service` is true).  
3. **Decision**: Use `request_changes` if any check fails (e.g., Check F’s invalid credential), otherwise `approve`.  
4. **Preserve alternative explanations**: For untested checks (C, D), defer to future evidence.  

**Cited Trajectory**: R11 (Steps 1–5, Observations V1–V4).  
**Unresolved Cases**: Checks C and D require further testing.
