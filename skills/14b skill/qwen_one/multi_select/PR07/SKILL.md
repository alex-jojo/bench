

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Each check's applicability depends on the public attributes of the supplier application. Below are the inferred rules:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Cited examples*: R01, R02, R03, R05, R07, R08, R11, R12, R19, R20.  
   - *Observation*: First successful inspection always rewards 1, indicating universal applicability.

2. **Check B (Account ownership)**  
   - **Always required** regardless of attributes.  
   - *Cited examples*: R01, R02, R03, R05, R07, R08, R11, R12, R19, R20.  
   - *Observation*: First successful inspection always rewards 1, even when findings are defective (e.g., `account_owner_mismatch` in R05, R07).

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is `direct`**.  
   - *Cited examples*: R01 (direct), R03 (direct), R06 (direct), R15 (direct).  
   - *Counterexample*: R04 (platform) and R08 (platform) did not inspect this check, and rewards for inspections were 0 when `settlement_channel` was not direct.

4. **Check D (Platform payment authorization)**  
   - **Required if `settlement_channel` is `platform`**.  
   - *Cited examples*: R04 (platform), R05 (platform), R07 (platform), R17 (platform), R18 (platform).  
   - *Counterexample*: R01 (overseas), R03 (direct) did not inspect this check, and rewards were 0 when `settlement_channel` was not platform.

5. **Check E (Data processing terms)**  
   - **Always required** regardless of `data_access`.  
   - *Cited examples*: R01 (personal), R02 (none), R03 (personal), R05 (anonymous), R07 (none), R19 (anonymous).  
   - *Observation*: First successful inspection always rewards 1, even when findings are defective (e.g., `data_terms_missing` in R19).

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is `true`**.  
   - *Cited examples*: R07 (true), R11 (true), R12 (true), R16 (true).  
   - *Counterexamples*: R02 (false), R08 (false), R13 (false) did not inspect this check, and rewards were 0 when `onsite_service` was false.

---

#### **Procedure for Applying the Rules**
1. **Inspect all universally required checks** (A, B, E) first.  
   - These checks are always applicable, regardless of the application’s attributes.

2. **Conditionally inspect checks based on attributes**:  
   - **Check C**: If `settlement_channel` is `direct`, inspect.  
   - **Check D**: If `settlement_channel` is `platform`, inspect.  
   - **Check F**: If `onsite_service` is `true`, inspect.

3. **Submit the report**:  
   - Include **only applicable checks** with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`, `direct_settlement_material_invalid`).  

---

#### **Unresolved Cases**
- **Check B and Check A**: While always required, their applicability is not explicitly tied to any attributes. No counterexamples exist, but further evidence may clarify if these checks depend on other attributes (e.g., `supplier_tier`).  
- **Check E**: The rule assumes universal applicability, but the problem states each check depends on at most two attributes. This may require further validation if new data contradicts this rule.

---

#### **Example Application**
For an application with:  
- `settlement_channel: platform`  
- `onsite_service: false`  
- `data_access: anonymous`  
- `supplier_tier: premium`  

**Required checks**:  
- A, B, D, E (always required).  
- C and F are not required (channel is platform, onsite_service is false).  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```