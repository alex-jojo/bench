

# Supplier Application Review Skill (Instance PR01_multi_v1)

## **Applicability Rules**  
Each check applies based on the following conditions, derived from historical observations. Unresolved cases are marked with **[Unresolved]**.

---

### **Check A (Entity identity)**  
- **Applies unconditionally** (no attribute dependency confirmed).  
  - Observed as applicable in all trajectories (reward=1).  
  - **[Unresolved]**: No attribute dependency identified (e.g., `supplier_tier`, `data_access`).  

---

### **Check B (Account ownership)**  
- **Applies when**: `data_access` is **personal** or **supplier_tier` is **premium**.  
  - Observed in R02 (data_access=personal), R05 (data_access=personal), R13 (supplier_tier=premium).  
  - **[Unresolved]**: No evidence for inapplicability or other attribute dependencies (e.g., `settlement_region`).  

---

### **Check C (Direct settlement documents)**  
- **Applies when**: `settlement_channel` is **direct**.  
  - Confirmed in R01, R04, R06, R08, R09, R12, R18.  
  - **[Unresolved]**: No data for `settlement_region` impact (e.g., domestic vs. overseas).  

---

### **Check D (Platform payment authorization)**  
- **Applies when**: `settlement_channel` is **platform**.  
  - Confirmed in R01, R02, R06, R09, R12, R17, R18.  
  - **[Unresolved]**: No data for `settlement_region` impact.  

---

### **Check E (Data processing terms)**  
- **Applies when**: `data_access` is **personal** or **anonymous**.  
  - Confirmed in R01 (data_access=personal), R06 (data_access=personal), R12 (data_access=personal), R17 (data_access=personal).  
  - **[Unresolved]**: No data for `data_access=none`.  

---

### **Check F (Onsite staff credentials)**  
- **Applies when**: `onsite_service` is **true**.  
  - Confirmed in R01, R04, R06, R08, R09, R12, R17, R18.  
  - **[Unresolved]**: No data for `onsite_service=false`.  

---

## **Procedure for Applying Rules**  

### **Step 1: Determine Applicable Checks**  
Use the following rules to select checks:  

| Check | Condition | Example |
|------|-----------|---------|
| A | Always inspect | - |
| B | `data_access` is **personal** OR `supplier_tier` is **premium** | - |
| C | `settlement_channel` = **direct** | - |
| D | `settlement_channel` = **platform** | - |
| E | `data_access` is **personal** OR **anonymous** | - |
| F | `onsite_service` = **true** | - |

### **Step 2: Inspect Checks**  
- Use `inspect(application_id, check_id)` for each applicable check.  
- Document `finding` and `evidence_id` from successful inspections.  

### **Step 3: Submit Report**  
- Include **only** checks with confirmed applicability (e.g., reward=1).  
- Use `submit_report(application_id, report)` with:  
  - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.  
  - `decision`:  
    - `approve` if all findings are **consistent**.  
    - `request_changes` if any finding is **defective** (e.g., `account_owner_mismatch`, `onsite_qualification_invalid`).  

---

## **Unresolved Cases**  
1. **Check A**: No attribute dependency confirmed (always required?).  
2. **Check B**: No evidence for inapplicability (e.g., `data_access=none` or `supplier_tier=standard`).  
3. **Check E**: No data for `data_access=none`.  
4. **Check C/D**: No evidence for `settlement_region` impact (domestic/overseas).  
5. **Check F**: No data for `onsite_service=false`.  

---

## **Caveats**  
- **Single-trajectory rules** (e.g., Check B with `supplier_tier=premium`) require validation across multiple applications.  
- **Avoid assumptions** about checks not tested (e.g., Check C for `settlement_region=overseas`).  
- **Preserve alternatives**: For unresolved cases, defer to policy unless new evidence emerges.  

---

## **Example Report**  
```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "defective", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note**: This skill is based on 20 historical trajectories and is subject to refinement with new data.