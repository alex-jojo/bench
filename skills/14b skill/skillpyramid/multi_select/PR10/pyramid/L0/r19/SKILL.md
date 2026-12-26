---
name: multi-select-pr10-r19
description: |
  Provisional Skill for Supplier Application Review (Based on Trajectory R19)
---

### Provisional Skill for Supplier Application Review (Based on Trajectory R19)

#### **Applicability Rules**  
Each check's applicability depends on **at most two public attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Observations from trajectory R19 inform the following:

---

#### **Check A: Entity identity**  
- **Applicable when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
- **Observation**: In R19, `data_access` was "anonymous" (not "none"), so the check was required (reward 1).  
- **Unresolved**: No evidence for when `data_access = "none"` (e.g., whether Check A is skipped).  

---

#### **Check B: Account ownership**  
- **Applicable when**: `settlement_channel` is **"platform"**.  
- **Observation**: In R19, `settlement_channel` was "platform", so the check was required (reward 1).  
- **Unresolved**: No evidence for when `settlement_channel = "direct"` (e.g., whether Check B is skipped).  

---

#### **Check F: Onsite staff credentials**  
- **Applicable when**: `onsite_service` is **true**.  
- **Observation**: In R19, `onsite_service` was false, so the check was **not required** (reward 0).  
- **Unresolved**: No evidence for when `onsite_service = true` (e.g., whether Check F is required).  

---

#### **Untested Checks (C, D, E)**  
- **Check C (Direct settlement documents)**: No inspection in R19.  
- **Check D (Platform payment authorization)**: No inspection in R19.  
- **Check E (Data processing terms)**: No inspection in R19.  
- **Unresolved**: No conditions inferred for these checks.  

---

### **Procedure for Applying Rules**  
1. **Inspect checks based on public attributes**:  
   - If `data_access` is not "none", inspect **Check A**.  
   - If `settlement_channel` is "platform", inspect **Check B**.  
   - If `onsite_service` is true, inspect **Check F**.  
   - For other checks (C, D, E), no conditions are known; they may be skipped unless further evidence is available.  

2. **Submit report**:  
   - Include only applicable checks (A, B, F in R19).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a defective finding (e.g., "account_owner_mismatch"), submit `request_changes`.  

---

### **Key Constraints**  
- **No assumptions** about checks beyond the observed conditions.  
- **Avoid generalizing** from a single example (e.g., Check A may not apply to all `data_access != "none"` cases).  
- **Preserve alternatives**: For untested conditions (e.g., `data_access = "none"`), do not assume applicability.  

**Cited Trajectory**: R19 (steps 1–4).
