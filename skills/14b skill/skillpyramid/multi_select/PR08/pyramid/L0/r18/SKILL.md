---
name: multi-select-pr08-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R18)**  
Each check applies based on the following conditions, inferred from the first successful inspection for the current application (P1). These rules are provisional and require further validation with additional data.

---

**Check A: Entity identity**  
- **Applies when**: `supplier_tier` is **premium** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No other examples to confirm if this is a fixed condition or if other attributes (e.g., `data_access`) might also influence applicability.

---

**Check B: Account ownership**  
- **Applies when**: `data_access` is **personal** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `settlement_region`) affecting applicability.

---

**Check C: Direct settlement documents**  
- **Applies when**: `settlement_channel` is **direct** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `supplier_tier`) affecting applicability.

---

**Check D: Platform payment authorization**  
- **No inspection** in this trajectory.  
- **Unresolved**: Cannot determine applicability conditions. Requires further testing.

---

**Check E: Data processing terms**  
- **Applies when**: `data_access` is **personal** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `onsite_service`) affecting applicability.

---

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is **true** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `settlement_region`) affecting applicability.

---

### **Procedure for Applying Rules**  
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select applicable checks** based on the above rules:  
   - **Always apply** checks for which the observed conditions match (e.g., if `data_access` is **personal**, apply **B** and **E**).  
   - **Skip checks** for which no conditions are met (e.g., **D** if `settlement_channel` is not **platform**).  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs. If any finding is **defective**, set the decision to **request_changes**.  

---

### **Limitations**  
- **Single-Example Constraints**: Rules are provisional and based on one trajectory (R18).  
- **Unresolved Cases**:  
  - **Check D** requires further testing.  
  - **Check A** and **Check B** may depend on additional attributes not tested here.  
- **No Always/Never Rules**: A single example cannot confirm universal conditions.  

---

### **Example Report Structure**  
For an application with:  
- `data_access`: **personal**  
- `settlement_channel`: **direct**  
- `onsite_service`: **true**  
- `supplier_tier`: **premium**  

**Applicable Checks**: A, B, C, E, F  
**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "...", "evidence_id": "..."},
    {"check_id": "B", "finding": "...", "evidence_id": "..."},
    {"check_id": "C", "finding": "...", "evidence_id": "..."},
    {"check_id": "E", "finding": "...", "evidence_id": "..."},
    {"check_id": "F", "finding": "...", "evidence_id": "..."}
  ],
  "decision": "request_changes"  // If any finding is defective
}
```  

**Note**: Replace `...` with actual findings and evidence IDs from inspections.
