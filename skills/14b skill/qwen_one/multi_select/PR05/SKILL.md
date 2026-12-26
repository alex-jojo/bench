

### Reusable Skill for Supplier Application Review

#### **Check Applicability Rules**
Each check is required based on the following conditions:

1. **Check A (Entity identity)**  
   - **Always required** for all applications.  
   - *Cited evidence*: All trajectories (e.g., R01, R02, R03, R09, R17) show `Check A` was inspected regardless of attributes.

2. **Check B (Account ownership)**  
   - **Always required** for all applications.  
   - *Cited evidence*: All trajectories (e.g., R01, R02, R03, R11, R18) show `Check B` was inspected regardless of attributes.

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is `direct`**.  
   - *Cited evidence*:  
     - R02 (direct): `Check C` inspected and applicable.  
     - R03 (direct): `Check C` inspected and applicable.  
     - R04 (direct): `Check C` inspected and applicable.  
     - *Counterexample*: R05 (platform): `Check C` not inspected.

4. **Check D (Platform payment authorization)**  
   - **Required if `settlement_channel` is `platform`**.  
   - *Cited evidence*:  
     - R01 (platform): `Check D` inspected and applicable.  
     - R05 (platform): `Check D` inspected and applicable.  
     - *Counterexample*: R02 (direct): `Check D` inspected but reward 0 (not applicable).

5. **Check E (Data processing terms)**  
   - **Required if `data_access` is `personal`**.  
   - *Cited evidence*:  
     - R02 (personal): `Check E` inspected and applicable.  
     - R06 (personal): `Check E` inspected and applicable.  
     - *Counterexample*: R04 (anonymous): `Check E` not inspected.

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is `true`**.  
   - *Cited evidence*:  
     - R05 (onsite_service: true): `Check F` inspected and applicable.  
     - R07 (onsite_service: true): `Check F` inspected and applicable.  
     - *Counterexample*: R03 (onsite_service: false): `Check F` not inspected.

---

#### **Procedure for Applying the Rules**
1. **Inspect Checks A and B** always.  
2. **Inspect Check C** if `settlement_channel` is `direct`.  
3. **Inspect Check D** if `settlement_channel` is `platform`.  
4. **Inspect Check E** if `data_access` is `personal`.  
5. **Inspect Check F** if `onsite_service` is `true`.  

---

#### **Report Submission**
- Include **only applicable checks** in the report.  
- Use the **finding** and **evidence_id** from the first successful inspection of each check.  
- **Decision**:  
  - `approve` if all applicable checks are `consistent`.  
  - `request_changes` if any applicable check has a `defective` finding (e.g., `subject_identity_mismatch`, `account_owner_mismatch`, etc.).  

---

#### **Unresolved Cases**
- **Check C/D**: No evidence of overlapping conditions (e.g., `settlement_channel` being both `direct` and `platform`).  
- **Check E**: No evidence for `data_access` values other than `personal`, `anonymous`, or `none`.  
- **Check F**: No evidence for `onsite_service` values other than `true` or `false`.  

This skill aligns with the policy of using up to two attributes per check and avoids assumptions beyond observed data.