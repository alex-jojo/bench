

# Supplier Application Review Skill (Instance PR01)

## Applicability Rules

### **Established Rules** (Confirmed by multiple trajectories)
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Confirmed in R01, R02, R06, R07, R08, R09, R12, R13, R14, R18, R20.  
   - **Unresolved**: No evidence for `settlement_channel == "platform"`.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: Confirmed in R02, R09, R18, R19.  
   - **Unresolved**: No evidence for `settlement_channel == "direct"`.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"` or `"anonymous"`  
   - **Observation**: Confirmed in R01, R05, R06, R09, R12, R13, R18.  
   - **Unresolved**: No evidence for `data_access == "none"`.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: Confirmed in R01, R04, R06, R07, R08, R09, R12, R13, R14, R18, R20.  
   - **Unresolved**: No evidence for `onsite_service == false`.

---

### **Unresolved Rules** (No definitive attribute conditions)
1. **Check A (Entity identity)**  
   - **Observation**: Applied in R01, R02, R05, R06, R07, R08, R09, R10, R11, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed. Could be always required or tied to `supplier_tier`, `data_access`, or other unobserved factors.

2. **Check B (Account ownership)**  
   - **Observation**: Applied in R01, R02, R05, R06, R07, R08, R09, R10, R11, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed. Could be always required or tied to `supplier_tier`, `data_access`, or other unobserved factors.

3. **Check C/D/E**:  
   - **Unresolved**: No evidence for `settlement_channel == "platform"` (Check C), `settlement_channel == "direct"` (Check D), or `data_access == "none"` (Check E).

---

## Procedure

### **Step 1: Evaluate Application Attributes**
Extract the following attributes from the application:
- `settlement_region` (domestic/overseas)
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)

---

### **Step 2: Apply Applicability Rules**
1. **Check C**:  
   - **Inspect** if `settlement_channel == "direct"`.  
   - **Skip** otherwise (no evidence for other conditions).

2. **Check D**:  
   - **Inspect** if `settlement_channel == "platform"`.  
   - **Skip** otherwise (no evidence for other conditions).

3. **Check E**:  
   - **Inspect** if `data_access == "personal"` or `"anonymous"`.  
   - **Skip** if `data_access == "none"` (no evidence for applicability).

4. **Check F**:  
   - **Inspect** if `onsite_service == true`.  
   - **Skip** if `onsite_service == false` (confirmed in R13, R16).

5. **Check A/B**:  
   - **Inspect** unconditionally unless ruled out by organizational policy.  
   - **No attribute dependency** confirmed, so inspect if required by policy.

---

### **Step 3: Submit Report**
1. **Include only applicable checks** with their findings and evidence IDs.  
2. **Decision**:  
   - **`approve`** if all applicable checks have consistent findings.  
   - **`request_changes`** if any applicable check has a defective finding (e.g., `inconsistent`, `missing`, `defective`).  
3. **Handle unresolved checks**:  
   - Include findings for **Check A/B** if inspected.  
   - Exclude **Check C/D/E** if not applicable (e.g., `settlement_channel != "direct"`, `data_access == "none"`).

---

## Unresolved Cases
- **Check A/B**: No attribute-based rules confirmed. Requires further data to determine if always required or conditional on `supplier_tier`, `data_access`, or other attributes.
- **Check C**: No evidence for `settlement_channel == "platform"` applicability.
- **Check D**: No evidence for `settlement_channel == "direct"` applicability.
- **Check E**: No evidence for `data_access == "none"` inapplicability.

---

## Caveats
- **Single-trajectory limitations**: Rules are based on observed data and may not be universally applicable. Further testing is required for unresolved checks.
- **Material defects**: A defective finding (e.g., `onsite_qualification_invalid`) does not disqualify the check but requires `request_changes`.
- **Attribute dependencies**: Assume checks A/B are always required unless ruled out by future data.

---

## Example Report
```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V3"},
    {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V4"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```

**Note**: This report includes applicable checks (C, E, F, A, B) and uses `request_changes` due to defective findings in F, A, and B.