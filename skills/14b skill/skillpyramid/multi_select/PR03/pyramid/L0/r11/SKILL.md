---
name: multi-select-pr03-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
From the observed trajectory **R11**, the following checks were applied and rewarded (`reward=1`) for the application **P1** with attributes:  
- `settlement_region`: overseas  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Evidence**: `evidence_id="V4"` confirmed valid documents.  

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Evidence**: `evidence_id="V2"` confirmed all required terms were present.  

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Evidence**: `evidence_id="V3"` revealed `qualification_valid=false`, leading to a finding of `onsite_qualification_invalid`.  

4. **Check A (Entity identity)**  
   - **Applicable**: Observed in this case, but **no attribute dependency** is evident.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Unresolved**: Whether this check is required for all applications or only under specific conditions (e.g., mismatched names).  

5. **Check B (Account ownership)**  
   - **Applicable**: Observed in this case, but **no attribute dependency** is evident.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Unresolved**: Whether this check is required for all applications or only under specific conditions (e.g., mismatched entity IDs).  

6. **Check D (Platform payment authorization)**  
   - **Not tested** in this trajectory.  
   - **Unresolved**: Conditions for applicability (e.g., `settlement_channel="platform"` or `settlement_region="overseas"`).  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** of the current application.  
2. **Select applicable checks** based on the inferred rules:  
   - Apply **Check C** if `settlement_channel="direct"`.  
   - Apply **Check E** if `data_access="personal"`.  
   - Apply **Check F** if `onsite_service=true`.  
   - Apply **Checks A and B** unconditionally (based on this example, though this may require further validation).  
   - Skip **Check D** unless `settlement_channel="platform"` or other conditions are confirmed.  
3. **Inspect each applicable check** using the `inspect` tool.  
4. **Compile findings** with `evidence_id` from each inspection.  
5. **Submit report** with:  
   - All applicable checks and their findings.  
   - Decision: `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**  
- **Check A and B**: No attribute dependency is evident from this example. Further data is needed to determine if they are universally required or conditional.  
- **Check D**: Not tested in this trajectory. Its conditions remain unknown.  

---

#### **Example Report for Application P1**  
```json
{
  "checks": [
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V5"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "C",
      "finding": "consistent",
      "evidence_id": "V4"
    },
    {
      "check_id": "E",
      "finding": "consistent",
      "evidence_id": "V2"
    },
    {
      "check_id": "F",
      "finding": "onsite_qualification_invalid",
      "evidence_id": "V3"
    }
  ],
  "decision": "request_changes"
}
```  

**Decision Rationale**: `request_changes` due to `onsite_qualification_invalid` in Check F. All other checks were consistent.  

--- 

**Citations**:  
- Trajectory **R11** (Steps 1–6).  
- Reward logic: `reward=1` for first valid inspection of applicable checks.
