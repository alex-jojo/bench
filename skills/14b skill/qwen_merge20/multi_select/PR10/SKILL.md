

# Supplier Application Review Skill

## **Applicability Rules**

### **Check A (Entity Identity)**
- **Applies when**: `supplier_tier` is **premium**.
- **Unresolved**: No evidence for other attributes (e.g., `data_access`, `settlement_region`).

### **Check B (Account Ownership)**
- **Applies when**: 
  - `supplier_tier` is **premium** (R01, R18), or 
  - `data_access` is **personal** (R18, R16).
- **Unresolved**: No evidence for other conditions (e.g., `onsite_service`, `settlement_channel`).

### **Check C (Direct Settlement Documents)**
- **Applies when**: `settlement_channel` is **direct**.
- **Conflict Note**: R02 claims this check **does not apply** when `settlement_channel` is direct (reward 0), but **majority sources (R06, R07, R08, R10, R14)** confirm it applies under this condition. Further validation required.

### **Check D (Platform Payment Authorization)**
- **Applies when**: `settlement_channel` is **platform**.

### **Check E (Data Processing Terms)**
- **Applies when**: `data_access` is **personal**.
- **Does not apply when**: `data_access` is **anonymous** (R01, R08).

### **Check F (Onsite Staff Credentials)**
- **Applies when**: `onsite_service` is **true**.

---

## **Procedure for Applying Rules**

1. **Identify Public Attributes**  
   Use the following attributes from the application:  
   - `settlement_region`  
   - `settlement_channel`  
   - `data_access`  
   - `onsite_service`  
   - `supplier_tier`

2. **Select Applicable Checks**  
   - **Check A**: If `supplier_tier` is **premium**.  
   - **Check B**: If `supplier_tier` is **premium** OR `data_access` is **personal**.  
   - **Check C**: If `settlement_channel` is **direct** (note conflict in R02).  
   - **Check D**: If `settlement_channel` is **platform**.  
   - **Check E**: If `data_access` is **personal**.  
   - **Check F**: If `onsite_service` is **true**.

3. **Inspect Checks**  
   Use `inspect(application_id, check_id)` for each applicable check.  
   - Include findings and evidence IDs in the report.  
   - **Do not inspect** checks with unresolved conditions unless additional data supports them.

4. **Submit Report**  
   - **Decision**:  
     - `approve` if all applicable checks are **consistent**.  
     - `request_changes` if any applicable check has a **defective finding** (e.g., `account_owner_mismatch`, `missing_terms`).  
   - **Include only checks with confirmed applicability** (e.g., A, B, C, D, E, F based on attributes).  

---

## **Unresolved Cases**

1. **Check A**:  
   - **Unresolved dependency**: No attribute (other than `supplier_tier`) confirmed to influence applicability.  
   - **Possible alternative**: May apply universally or depend on untested attributes (e.g., `data_access`).

2. **Check B**:  
   - **Multiple conditions**: May apply under `supplier_tier: premium` or `data_access: personal`, but no data confirms exclusivity.  
   - **Conflict risk**: Could overlap with other checks (e.g., `data_access: personal` and `supplier_tier: premium`).

3. **Check C**:  
   - **Conflict in R02**: Claims inapplicability when `settlement_channel: direct`, but majority sources (R06, R07, etc.) confirm applicability.  
   - **Recommendation**: Revisit with additional data to resolve.

4. **Check A/B**:  
   - **No always/never rules**: Single examples (R01, R18) cannot establish universal rules.  
   - **Need further validation** to confirm if these checks are always required or context-dependent.

---

## **Example Report (Based on R01)**

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```

---

## **Caveats**

- **Single-example limitations**: Rules for A, B, and C require validation with additional trajectories.  
- **Preserve alternatives**: For unresolved checks (e.g., A, B), avoid assuming always/never rules.  
- **Conflict resolution**: If `settlement_channel: direct` and `settlement_channel: platform` both apply, prioritize based on observed data (e.g., C for direct, D for platform).  

**Cite**: Trajectories R01–R20 for observed conditions and unresolved cases.