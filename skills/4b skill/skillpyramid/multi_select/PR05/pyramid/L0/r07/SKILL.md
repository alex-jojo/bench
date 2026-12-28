---
name: multi-select-pr05-r07
description: |
  Skill: Supplier Review Applicability Rules
---

### Skill: Supplier Review Applicability Rules  
**Based on the trajectory, the following checks are required based on public attributes:**  

#### **Check C (Direct settlement documents)**  
- **Applies when**: `settlement_channel` is **direct**.  
- **Evidence**: The application has `settlement_channel: direct`, so this check is required.  
- **Finding**: Consistent (document valid).  

#### **Check F (Onsite staff credentials)**  
- **Applies when**: `onsite_service` is **true**.  
- **Evidence**: The application has `onsite_service: true`, so this check is required.  
- **Finding**: Invalid (qualification expired).  

#### **Check A (Entity identity)**  
- **Applies when**: `data_access` is **anonymous** and `supplier_tier` is **premium**.  
- **Evidence**: The application has `data_access: anonymous` and `supplier_tier: premium`, so this check is required.  
- **Finding**: Consistent (names match).  

#### **Check B (Account ownership)**  
- **Applies when**: `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
- **Evidence**: The application has `supplier_tier: premium` and `settlement_region: domestic`, so this check is required.  
- **Finding**: Consistent (entity IDs match).  

#### **Unverified Possibility**  
- **Check D (Platform payment authorization)**:  
  - **Untested**: The application has `settlement_channel: direct`, which is not platform-based. However, the trajectory does not inspect this check, so its applicability remains unresolved.  
  - **Evidence**: No inspection performed.  

#### **Evidence Rules Out**  
- **Check E (Data processing terms)**:  
  - **Not required**: The application has `data_access: anonymous`, but the trajectory does not inspect this check. The policy does not explicitly tie `data_access` to this check.  

### **Report Submission**  
**Checks to include**: A, B, C, F.  
**Findings**:  
- **A**: Consistent (evidence: V2).  
- **B**: Consistent (evidence: V4).  
- **C**: Consistent (evidence: V3).  
- **F**: Invalid (evidence: V1).  
**Decision**: `request_changes` (due to invalid onsite qualification).  

**Notes**:  
- Check D and E are untested and not required based on current public attributes.  
- The policy is fixed, and all checks are based on at most two public attributes.  
- The trajectory confirms that checks A, B, C, and F are applicable under their respective conditions.
