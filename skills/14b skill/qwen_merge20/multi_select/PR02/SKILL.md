

# Supplier Application Review Skill (PR02)

## **Application Procedure**
1. **Identify public attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Inspect checks** based on the following rules:
   - **Check C (Direct settlement documents)**: Inspect if `settlement_channel == "direct"`.
   - **Check D (Platform payment authorization)**: Inspect if `settlement_channel == "platform"`.
   - **Check E (Data processing terms)**: Inspect if `data_access == "personal"`.
   - **Check F (Onsite staff credentials)**: Inspect if `onsite_service == true`.
   - **Check B (Account ownership)**: Inspect if `supplier_tier == "premium"` (tentative; see unresolved cases).
   - **Check A (Entity identity)**: Always inspect (no clear attribute dependency confirmed).

3. **Submit report** with all applicable checks:
   - Include findings and evidence IDs from inspections.
   - Use `decision: "approve"` if all applicable checks are consistent.
   - Use `decision: "request_changes"` if any applicable check has a defective finding.

---

## **Conditional Rules**

| Check ID | Applies When | Evidence | Unresolved Cases |
|---------|--------------|----------|------------------|
| **C** | `settlement_channel == "direct"` | R03, R06, R13, R14, R15, R16, R17, R19, R20 | No data for `settlement_channel == "platform"` |
| **D** | `settlement_channel == "platform"` | R03, R06, R07, R11, R13, R14, R15, R16, R17, R19, R20 | No data for `settlement_channel == "direct"` |
| **E** | `data_access == "personal"` | R03, R06, R07, R13, R14, R16, R17, R19, R20 | No data for `data_access == "anonymous"` or `"none"` |
| **F** | `onsite_service == true` | R01, R03, R06, R07, R08, R11, R13, R14, R15, R16, R17, R19, R20 | No data for `onsite_service == false` |
| **B** | `supplier_tier == "premium"` (tentative) | R01, R06, R07, R19 | Conflicting evidence in R04 (linked to `settlement_region` and `settlement_channel`) |
| **A** | Always inspect (no attribute dependency confirmed) | R01, R06, R07, R15, R16, R18, R19 | No clear attribute link; may depend on unobserved factors |

---

## **Unresolved Cases**
1. **Check A (Entity identity)**:  
   - No attribute dependency confirmed. May be universally required or depend on unobserved factors (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership)**:  
   - Tentatively linked to `supplier_tier == "premium"` (R01, R06, R07, R19), but R04 suggests dependency on `settlement_region` and `settlement_channel`. Further data required to resolve.

3. **Check C/D**:  
   - No evidence for applicability when `settlement_channel` is not `"direct"`/`"platform"`.  

4. **Check E**:  
   - No evidence for applicability when `data_access == "anonymous"` or `"none"`.

5. **Check F**:  
   - No data for `onsite_service == false` cases. May depend on additional attributes (e.g., `data_access`).

6. **Interactions between attributes**:  
   - No evidence of combined conditions (e.g., `settlement_region` + `data_access`).

---

## **Key Notes**
- **Single-example limitations**: Rules are provisional and require validation with additional trajectories.
- **Material validity vs. applicability**: A defective material (e.g., invalid certificate) may still earn a reward of **1** if the check applies.
- **Always/never rules**: Cannot be confirmed from single examples. For instance, Check B may depend on `supplier_tier` or other attributes not observed here.

---

## **Example Application**
For an application with:  
```json
{
  "settlement_channel": "direct",
  "data_access": "personal",
  "onsite_service": true,
  "supplier_tier": "premium"
}
```  
**Required checks**: C, D, E, F, B, A.  
**Report**:  
```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```  

This skill must be refined with additional trajectories to confirm unresolved dependencies.