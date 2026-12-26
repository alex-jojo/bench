---
name: multi-select-pr10-r05
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Check F (Onsite Staff Credentials)**  
**Applicability Rule**:  
- **Required when `onsite_service` is `true`**.  
- Observed in trajectory **R05** (step 1): `onsite_service: true` triggered check F.  
- **Evidence**: `finding: consistent`, `evidence_id: V1`.  

---

#### **Check A (Entity Identity)**  
**Observations**:  
- Applied in trajectory **R05** (step 2) with `finding: consistent`.  
- **No clear attribute dependency** in this example.  
- **Unresolved**: Cannot confirm if it depends on attributes (e.g., `supplier_name` or `credential_name`), which are not public attributes.  

---

#### **Check B (Account Ownership)**  
**Observations**:  
- Applied in trajectory **R05** (step 3) with `finding: account_owner_mismatch`.  
- **No clear attribute dependency** in this example.  
- **Unresolved**: Cannot confirm if it depends on attributes like `supplier_tier` (premium in this case) or other factors.  

---

#### **Untested Possibilities vs. Ruled-Out Conditions**  
- **Untested**:  
  - Check C (Direct settlement documents), D (Platform payment authorization), E (Data processing terms) were **not inspected** in this trajectory.  
  - No evidence to rule out their applicability under current conditions.  
- **Ruled Out**:  
  - No checks were invalidated by the evidence in this case.  

---

#### **Procedure for Future Applications**  
1. **Check F**: Inspect if `onsite_service: true`.  
2. **Check A/B**: Apply unconditionally (based on this example, though unresolved).  
3. **Other Checks**: Inspect if attributes suggest relevance (e.g., `settlement_channel: platform` for check D).  
4. **Report**: Include findings from all applicable checks and decide `approve` or `request_changes` based on defects.  

**Note**: This skill is provisional. Further trajectories are needed to resolve dependencies for checks A, B, C, D, E.
