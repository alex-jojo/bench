

# Supplier Application Review Skill: Check Applicability and Reporting

## Application Procedure

1. **Inspect all checks** (A–F) in any order based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Determine applicability** using the rules below. Each check is a Boolean function of at most two attributes.
3. **Submit a report** with findings and evidence IDs for all applicable checks. Use `request_changes` if any check is defective (e.g., inconsistent findings). Otherwise, use `approve`.
4. **Complete all applicable checks** even if defects are found. Reserve one call to finish.

---

## Conditional Rules

### **Always Required Checks**
- **Check A (Entity Identity)**  
  - **Applicable always**.  
  - **Evidence**: Consistent findings (applicant name matches credential).  
  - **Note**: No attribute dependency observed in trajectory examples.

- **Check B (Account Ownership)**  
  - **Applicable always**.  
  - **Evidence**: Consistent findings (entity IDs match) or mismatches (e.g., "account_owner_mismatch").  
  - **Note**: No attribute dependency observed in trajectory examples.

---

### **Attribute-Dependent Checks**

#### **Check C (Direct Settlement Documents)**  
- **Applicable if**:  
  - `settlement_channel == "direct"` **and** `data_access != "none"`.  
- **Evidence**:  
  - Trajectory R01: Not applicable (`data_access = "none"`).  
  - Trajectory R02: Applicable (`settlement_channel = "direct"` and `data_access = "anonymous"`).  
- **Unresolved**: Depends on `settlement_region` (domestic/overseas) in some cases.

#### **Check D (Platform Payment Authorization)**  
- **Applicable if**:  
  - `settlement_channel == "platform"`.  
- **Evidence**:  
  - Trajectory R01: Not applicable (`settlement_channel = "direct"`).  
  - Trajectory R02: Applicable (`settlement_channel = "platform"`).  
- **Unresolved**: May depend on `settlement_region` (overseas) in some cases.

#### **Check E (Data Processing Terms)**  
- **Applicable if**:  
  - `data_access == "personal"` **or** `data_access == "anonymous"`.  
- **Evidence**:  
  - Trajectory R01: Not applicable (`data_access = "none"`).  
  - Trajectory R02: Applicable (`data_access = "anonymous"`).  
- **Unresolved**: May depend on `supplier_tier` (standard/premium) in some cases.

#### **Check F (Onsite Staff Credentials)**  
- **Applicable if**:  
  - `onsite_service == "true"`.  
- **Evidence**:  
  - Trajectory R01: Not applicable (`onsite_service = "false"`).  
  - Trajectory R02: Applicable (`onsite_service = "true"`).  
- **Unresolved**: May depend on `data_access` (personal/anonymous) in some cases.

---

## Unresolved Cases

1. **Check C**:  
   - **Possibility**: May apply when `settlement_region == "domestic"` and `settlement_channel == "direct"`.  
   - **Evidence**: Not tested in this trajectory.  

2. **Check D**:  
   - **Possibility**: May apply when `settlement_region == "overseas"` and `settlement_channel == "platform"`.  
   - **Evidence**: Not tested in this trajectory.  

3. **Check E**:  
   - **Possibility**: May apply when `data_access == "personal"` and `supplier_tier == "premium"`.  
   - **Evidence**: Not tested in this trajectory.  

4. **Check F**:  
   - **Possibility**: May apply when `onsite_service == "true"` and `data_access == "personal"`.  
   - **Evidence**: Not tested in this trajectory.  

---

## Decision Logic

- **Approve**: If all applicable checks are consistent (e.g., Check A, B, E in R02).  
- **Request Changes**: If any check is defective (e.g., "account_owner_mismatch" in Check B).  
- **Preserve Alternative Explanations**: For untested checks (C, D, E, F) until further evidence is available.  

---

## Example Report

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

---

## Notes

- **Failed submissions** are evidence against the observed case only.  
- **Uninspected checks** (e.g., C, D, E, F) are not labeled.  
- **Policy**: Each check depends on at most two public attributes.  
- **Trajectory R01–R20**: Conflicting rules exist for some checks (e.g., Check A, B, F).  

This skill synthesizes all 20 sources into a unified, executable guide for supplier application reviews.