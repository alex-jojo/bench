

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Based on historical trajectories, the applicability of each check depends on specific attributes of the supplier application:

1. **Check A (Entity identity)**  
   - **Applicable always**.  
   - *Observation*: In most cases, Check A was inspected and rewarded `1` (e.g., R01, R02, R04). However, in **R09**, the first inspection of Check A had a reward of `0`, suggesting inapplicability. This may be due to a data anomaly or an unobserved attribute (e.g., `supplier_tier` or `settlement_region`), but no clear rule was confirmed.  
   - *Unresolved*: Requires further data to clarify conditions for inapplicability.

2. **Check B (Account ownership)**  
   - **Always applicable**.  
   - *Observation*: Inspected in all trajectories where it was included (e.g., R02, R05, R07). Rewards were `1` regardless of findings (e.g., `account_owner_mismatch` in R05).  
   - *Rule*: Required regardless of attributes.

3. **Check C (Direct settlement documents)**  
   - **Applicable only when `settlement_channel` is `direct`**.  
   - *Observation*: In R01 (channel: `direct`), Check C was applied and rewarded `1`. In R02 (channel: `platform`), Check C was inspected but rewarded `0`.  
   - *Rule*: Required if `settlement_channel == "direct"`.

4. **Check D (Platform payment authorization)**  
   - **Applicable only when `settlement_channel` is `platform`**.  
   - *Observation*: In R02 (channel: `platform`), Check D was rewarded `1`. In R01 (channel: `direct`), Check D was inspected but rewarded `0`.  
   - *Rule*: Required if `settlement_channel == "platform"`.

5. **Check E (Data processing terms)**  
   - **Applicable when `data_access` is `anonymous` or `personal`**.  
   - *Observation*: In R06 (data_access: `anonymous`), Check E was applied and rewarded `1`. In R01 (data_access: `none`), Check E was not inspected.  
   - *Rule*: Required if `data_access != "none"`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable only when `onsite_service` is `true`**.  
   - *Observation*: In R05 (onsite_service: `true`), Check F was applied and rewarded `1`. In R01 (onsite_service: `false`), Check F was not inspected.  
   - *Rule*: Required if `onsite_service == true`.

---

### **Procedure for Applying Rules and Submitting the Report**
1. **Inspect Checks Based on Attributes**:
   - **Check A**: Always inspect.  
   - **Check B**: Always inspect.  
   - **Check C**: Inspect only if `settlement_channel == "direct"`.  
   - **Check D**: Inspect only if `settlement_channel == "platform"`.  
   - **Check E**: Inspect only if `data_access != "none"`.  
   - **Check F**: Inspect only if `onsite_service == true`.

2. **Collect Findings and Evidence IDs**:
   - For each applicable check, record the `finding` (e.g., "consistent", "account_owner_mismatch") and `evidence_id` from the inspection result.

3. **Submit Report**:
   - Include all applicable checks with their findings and evidence IDs.
   - **Decision**:
     - **Approve** if all applicable checks have "consistent" findings.
     - **Request changes** if any applicable check has a defective finding (e.g., "account_owner_mismatch", "data_terms_missing").

---

### **Example Submission**
For an application with:
- `settlement_channel == "direct"`,  
- `data_access == "personal"`,  
- `onsite_service == true`,  
- `supplier_tier == "premium"`.

**Applicable Checks**:  
- A, B, C, E, F.  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```

---

### **Unresolved Cases**
- **Check A**: No clear attribute rule confirmed. Requires further data to resolve inapplicability in cases like R09.  
- **Check E**: Confirmed for `data_access != "none"`, but edge cases (e.g., incomplete terms) may need explicit validation.  

**Trajectory References**:  
- R01, R02, R05, R09, R10, R11, R15 for Check A and E.  
- R02, R01 for Check C and D.  
- R05, R07, R11 for Check F.