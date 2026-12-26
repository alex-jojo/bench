---
name: multi-select-pr10-r07
description: |
  Supplier Application Review Rules with Reused Direct Settlement Check
---

### Supplier Application Review Rules with Reused Direct Settlement Check

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Applies when**: No explicit attribute dependency observed.  
   - **Observation**: Inspected successfully with no attribute correlation.  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Reuse**: [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Document verification]  
   - **Evidence**: Certificate validity and issuer verification confirmed via reused skill.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: Inspected successfully for `data_access: personal`.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: Inspected successfully for `onsite_service: true`.  

#### **Unresolved Cases**
- **Check B (Account ownership)**: Not inspected.  
- **Check D (Platform payment authorization)**: Not inspected.  

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., Check C uses `settlement_channel`).  
- No attribute interactions observed.  

#### **Procedure for New Applications**
1. Inspect **Checks C, E, F** if `settlement_channel == "direct"`, `data_access == "personal"`, or `onsite_service == true`, respectively.  
   - **Check C**: Reuse `check-direct-settlement-documents` for direct settlements.  
2. Inspect **Check A** as a default.  
3. Reserve inspections for **Checks B and D** if additional attributes (e.g., `supplier_tier`) are relevant.  
4. Submit report with findings and evidence IDs for all applicable checks. Use `approve` if consistent; otherwise, request changes.  

#### **Citations**
- **Check C**: Reused from `check-direct-settlement-documents` when `settlement_channel: direct`.  
- **Check E**: Verified for `data_access: personal`.  
- **Check F**: Verified for `onsite_service: true`.
