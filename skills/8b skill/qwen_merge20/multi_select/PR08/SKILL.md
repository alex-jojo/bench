

```markdown
# Supplier Application Review Skill (PR08)

## Application Procedure
1. **Determine Applicability** using the five public attributes:
   - `settlement_region` (domestic/overseas)
   - `settlement_channel` (direct/platform)
   - `data_access` (none/anonymous/personal)
   - `onsite_service` (true/false)
   - `supplier_tier` (standard/premium)

2. **Inspect Required Checks** in any order:
   - **Check A (Entity Identity)**: Always required (no attribute dependency confirmed)
   - **Check B (Account Ownership)**: Required if `supplier_tier == "premium"`
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`
   - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`

3. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs from inspections
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any applicable check has a defective finding

4. **Complete All Applicable Checks** even after finding defects

---

## Conditional Rules

### ✅ Confirmed Rules
1. **Check B (Account Ownership)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Evidence**: R01, R02, R06, R10, R18

2. **Check C (Direct Settlement Documents)**  
   - **Applicable if**: `settlement_channel == "direct"`  
   - **Evidence**: R01, R03, R08, R10, R18

3. **Check D (Platform Payment Authorization)**  
   - **Applicable if**: `settlement_channel == "platform"`  
   - **Evidence**: R01, R04, R05, R09, R10, R18

4. **Check E (Data Processing Terms)**  
   - **Applicable if**: `data_access == "personal"`  
   - **Evidence**: R01, R05, R09, R10, R18

5. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service == true`  
   - **Evidence**: R01, R05, R09, R10, R18

6. **Check A (Entity Identity)**  
   - **Always Required** (no attribute dependency confirmed)  
   - **Evidence**: R01, R02, R05, R07, R10, R18

---

## ❗ Unresolved Cases

### Check B (Account Ownership)
- **Possibility**: May also depend on `settlement_region` or `data_access` (untested)

### Check C (Direct Settlement Documents)
- **Possibility**: May also depend on `settlement_region` (e.g., overseas vs. domestic) (untested)

### Check D (Platform Payment Authorization)
- **Possibility**: May depend on `settlement_region` (untested)

### Check E (Data Processing Terms)
- **Possibility**: May also depend on `supplier_tier` (untested)

### Check F (Onsite Staff Credentials)
- **Possibility**: May depend on `supplier_tier` (untested)

### Check A (Entity Identity)
- **Possibility**: May depend on `settlement_region` or `supplier_tier` (untested)

---

## 📌 Citation References
- **Check B**: R01 (step 4), R02 (step 6), R06 (step 4), R10 (step 5), R18 (step 5)
- **Check C**: R01 (step 3), R03 (step 3), R08 (step 1), R10 (step 2), R18 (step 2)
- **Check D**: R01 (step 5), R04 (step 2), R05 (step 4), R09 (step 1), R10 (step 4), R18 (step 4)
- **Check E**: R01 (step 6), R05 (step 3), R09 (step 3), R10 (step 5), R18 (step 5)
- **Check F**: R01 (step 1), R05 (step 5), R09 (step 3), R10 (step 4), R18 (step 4)
- **Check A**: R01 (step 1), R02 (step 5), R05 (step 2), R07 (step 2), R10 (step 4), R18 (step 2)

---

## 🚨 Conflict Resolution
- **Check D vs. Check C**: Conflicting conditions (direct vs. platform) are mutually exclusive per R01, R03, R08, R10
- **Check B vs. Check A**: No conflict; both are always required for premium tier (R02, R06, R18)
- **Check E vs. Check D**: No overlap; data_access and settlement_channel are independent attributes

---

## 📝 Notes
- **Defective Material**: A defective finding (e.g., `account_owner_mismatch`) triggers `request_changes` regardless of other checks
- **Uninspected Checks**: No penalty for uninspected checks; only applicable checks are required in the report
- **Tool Call Budget**: 12 calls allowed (including submission). Reserve one call for final submission
``` 

This skill synthesizes all 20 sources into a single, executable guide, preserving distinct cases, resolving conflicts where possible, and clearly marking unresolved conditions.