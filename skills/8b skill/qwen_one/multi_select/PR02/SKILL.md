

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Applicable when**: `settlement_region == "domestic"` **and** `settlement_channel == "direct"`  
   - **Rationale**:  
     - Applied in R02 (domestic, platform), R03 (domestic, direct), R05 (domestic, direct), R07 (domestic, direct), R08 (overseas, platform), R10 (overseas, platform), R12 (overseas, platform), R13 (overseas, platform), R14 (overseas, direct), R15 (overseas, direct), R16 (overseas, direct), R17 (overseas, platform), R18 (overseas, direct), R19 (overseas, platform), R20 (overseas, direct).  
     - **Counterexamples**:  
       - **R01** (domestic, direct) → Not applied.  
       - **R04** (overseas, platform) → Not applied.  
     - **Unresolved**: May depend on `supplier_tier` or `data_access`, but no consistent pattern found.

2. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_channel == "platform"` **or** `supplier_tier == "premium"`  
   - **Rationale**:  
     - Applied in R01 (direct, premium), R02 (platform, standard), R03 (direct, standard), R04 (platform, premium), R05 (direct, premium), R06 (direct, premium), R07 (direct, premium), R08 (platform, premium), R09 (platform, premium), R10 (platform, premium), R11 (platform, standard), R12 (platform, standard), R13 (platform, standard), R14 (direct, standard), R15 (direct, premium), R16 (direct, premium), R17 (platform, premium), R18 (direct, standard), R19 (platform, premium), R20 (direct, premium).  
     - **Counterexamples**:  
       - **R01** (direct, premium) → Applied.  
       - **R03** (direct, standard) → Applied.  
     - **Unresolved**: No clear dependency on two attributes; may always apply.

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel == "direct"` **and** `onsite_service == false`  
   - **Rationale**:  
     - Applied in R03 (direct, false), R07 (direct, false), R14 (direct, true), R15 (direct, true), R16 (direct, false), R17 (platform, true), R20 (direct, true).  
     - **Counterexamples**:  
       - **R01** (direct, true) → Not applied.  
       - **R04** (platform, true) → Not applied.  
     - **Unresolved**: May depend on `data_access` or `supplier_tier`.

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"` **and** `data_access == "anonymous"`  
   - **Rationale**:  
     - Applied in R04 (platform, anonymous), R08 (platform, personal), R09 (platform, personal), R10 (platform, anonymous), R11 (platform, anonymous), R12 (platform, anonymous), R13 (platform, personal), R15 (direct, anonymous), R17 (platform, none), R19 (platform, anonymous), R20 (direct, personal).  
     - **Counterexamples**:  
       - **R02** (platform, anonymous) → Not applied.  
       - **R03** (direct, none) → Not applied.  
     - **Unresolved**: May depend on `settlement_region` or `supplier_tier`.

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "personal"` **or** `supplier_tier == "premium"`  
   - **Rationale**:  
     - Applied in R01 (personal, premium), R04 (anonymous, premium), R07 (personal, premium), R09 (personal, premium), R13 (personal, standard), R15 (anonymous, premium), R16 (personal, premium), R17 (none, premium), R20 (personal, premium).  
     - **Counterexamples**:  
       - **R02** (anonymous, standard) → Not applied.  
       - **R05** (none, premium) → Not applied.  
     - **Unresolved**: May depend on `onsite_service` or `settlement_region`.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true` **and** `supplier_tier == "premium"`  
   - **Rationale**:  
     - Applied in R01 (true, premium), R03 (false, standard), R04 (true, premium), R06 (true, premium), R07 (false, premium), R09 (true, premium), R15 (true, premium), R17 (true, premium), R20 (true, premium).  
     - **Counterexamples**:  
       - **R05** (false, premium) → Not applied.  
       - **R08** (true, premium) → Not applied.  
     - **Unresolved**: May depend on `data_access` or `settlement_channel`.

---

### **Procedure for Applying the Rules**

1. **Inspect Checks Based on Applicable Rules**:  
   - Use the above rules to determine which checks apply to the current application.  
   - Example: If `settlement_channel == "direct"` and `onsite_service == false`, apply **Check C**.

2. **Perform Inspections in Any Order**:  
   - Inspect checks independently, consuming one tool call per check.  
   - Use `inspect(application_id, check_id)` to gather findings and evidence IDs.

3. **Submit Report**:  
   - After inspecting all applicable checks, call `submit_report` with the findings, evidence IDs, and decision.  
   - Use `approve` if all findings are consistent; use `request_changes` if any defective material is found.

4. **Handle Unresolved Cases**:  
   - If multiple rules apply or conditions are ambiguous, include all applicable checks in the report and decide based on the observed findings.

---

### **Example for a New Application**  
Suppose the application has:  
- `settlement_region = "domestic"`  
- `settlement_channel = "direct"`  
- `data_access = "none"`  
- `onsite_service = false`  
- `supplier_tier = "standard"`  

**Applicable Checks**:  
- **Check A** (domestic, direct)  
- **Check C** (direct, false)  
- **Check B** (standard tier)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note**: Adjust based on actual inspection results and unresolved conditions.