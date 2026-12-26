---
name: multi-select-pr04-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R11**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R11, `onsite_service: true` triggered Check F. The finding was "onsite_qualification_invalid" due to invalid credentials.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `onsite_service: false` might still require Check F in some cases, but this is untested).

2. **Check A (Entity Identity)**  
   - **Applies**: Observed as applicable in R11, but **no attributes** were explicitly tied to its requirement.  
   - **Unresolved**: No evidence links Check A to specific attributes (e.g., `supplier_tier`, `settlement_region`). Could be always required or depend on untested conditions.

3. **Check B (Account Ownership)**  
   - **Applies when**: `data_access: none` **and** `supplier_tier: premium` (in R11).  
   - **Unresolved**: This may not be the only condition. For example, `data_access: none` alone or `supplier_tier: premium` alone might also trigger Check B (untested).

4. **Checks C, D, E**  
   - **No evidence** of applicability in R11.  
   - **Unresolved**: Could depend on attributes like `settlement_channel: platform` (Check D) or `data_access: personal` (Check E), but these remain untested.

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**  
   - For **Check F**: Always inspect if `onsite_service: true`.  
   - For **Check A**: Inspect unconditionally (tentative; requires more data).  
   - For **Check B**: Inspect if `data_access: none` **and** `supplier_tier: premium` (tentative).  
   - For **Checks C, D, E**: No conditions observed; inspect only if new evidence emerges (e.g., `settlement_channel: platform` for Check D).

2. **Submit Report**  
   - Include findings for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., Check F’s "onsite_qualification_invalid").  
   - Example from R11:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V2"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Limitations and Unresolved Cases**
- **Check A**: No attribute dependency confirmed; could be always required.  
- **Check B**: Tentative rule based on one example; other combinations (e.g., `data_access: none` alone) untested.  
- **Checks C, D, E**: No applicability observed in R11; require additional data to determine conditions.  

**Cite**: Trajectory R11, steps 1–4 (observed checks A, B, F).
