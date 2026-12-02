

### Reusable Skill for Supplier Application Review

---

#### **Check Applicability Rules**

**Check A: Entity identity**  
- **Always required** (independent of attributes).  
- **Observation**: All historical cases inspected Check A, with rewards of `1` (applicable) or `0` (not applicable) based on name match in material, not attribute conditions.  
- **Example**: R01, R04, R18 (reward `1`/`0` based on name match).  

**Check B: Account ownership**  
- **Always required** (independent of attributes).  
- **Observation**: All historical cases inspected Check B, with rewards of `1` (applicable) or `0` (not applicable) based on entity ID match in material, not attribute conditions.  
- **Example**: R10, R15 (reward `1`/`0` based on entity ID match).  

**Check C: Direct settlement documents**  
- **Applicable when**: `settlement_channel == "direct"`.  
- **Observation**: Inspected only when `settlement_channel` was `direct` (e.g., R02, R04, R14, R20). Rewards `1`/`0` based on document validity, not attribute conditions.  
- **Counterexample**: R08 (settlement_channel: `platform`, reward `0` for Check C).  

**Check D: Platform payment authorization**  
- **Applicable when**: `settlement_channel == "platform"` **and** `supplier_tier == "premium"`.  
- **Observation**: Inspected only in cases where both conditions were met (e.g., R03, R05). Rewards `1`/`0` based on signature verification.  
- **Counterexample**: R07 (settlement_channel: `platform`, supplier_tier: `standard`, reward `0`).  

**Check E: Data processing terms**  
- **Unresolved conditions**:  
  - **Possible rule**: Applicable when `data_access != "none"` (personal or anonymous).  
  - **Contradictory evidence**:  
    - R03 (data_access: `none`, reward `0` for Check E).  
    - R05 (data_access: `anonymous`, reward `0` for Check E).  
  - **Need further data** to confirm dependency on `data_access` or other attributes.  

**Check F: Onsite staff credentials**  
- **Applicable when**: `onsite_service == true`.  
- **Observation**: Inspected only when `onsite_service` was `true` (e.g., R03, R04, R05). Rewards `1`/`0` based on staff qualification validity.  
- **Counterexample**: R06 (onsite_service: `false`, reward `0` for Check F).  

---

#### **Procedure for Applying Rules**

1. **Inspect all checks** based on the inferred rules:  
   - **Always inspect A and B**.  
   - **Inspect C** if `settlement_channel == "direct"`.  
   - **Inspect D** if `settlement_channel == "platform"` **and** `supplier_tier == "premium"`.  
   - **Inspect E** if `data_access != "none"` (tentative rule).  
   - **Inspect F** if `onsite_service == true`.  

2. **Submit report**:  
   - Include **only applicable checks** (based on rules and inspection findings).  
   - **Decision**:  
     - `approve` if all applicable checks have `finding == "consistent"`.  
     - `request_changes` if any applicable check has a defective finding (e.g., `subject_identity_mismatch`, `account_owner_mismatch`).  

---

#### **Unresolved Cases**  
- **Check E**: No conclusive rule derived from historical data. Further evidence is needed to determine dependency on `data_access` or other attributes.  

---

#### **Example Application**  
For an application with:  
- `settlement_channel == "direct"`,  
- `data_access == "personal"`,  
- `onsite_service == true`,  
- `supplier_tier == "standard"`:  

- **Inspect**: A, B, C, F.  
- **Skip**: D (supplier_tier not premium), E (tentative rule not confirmed).  
- **Report**: Include findings for A, B, C, F. If all consistent, approve. Otherwise, request changes.  

--- 

**Note**: Always prioritize inspection results over inferred rules. Use material validity and findings to finalize decisions.