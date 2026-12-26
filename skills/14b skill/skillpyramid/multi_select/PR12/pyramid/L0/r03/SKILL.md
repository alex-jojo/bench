---
name: multi-select-pr12-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R03**
**Trajectory ID:** R03  
**Application Attributes:**  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: premium  

---

#### **Check A: Entity identity**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:** No public attributes directly relate to entity name verification.  
- **Unresolved Condition:** Cannot determine applicability rules from this single example. May require further data.  

---

#### **Check B: Account ownership**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `settlement_region`: domestic  
  - `settlement_channel`: platform  
- **Inferred Rule:** Likely required when **`settlement_region` is domestic AND `settlement_channel` is platform**.  
- **Untested Possibility:** May also apply to other combinations (e.g., overseas + direct).  

---

#### **Check C: Direct settlement documents**  
- **Observation:** Applied and rewarded `0` (finding: consistent).  
- **Attributes:**  
  - `settlement_channel`: platform  
- **Inferred Rule:** **Not required** when `settlement_channel` is **platform**.  
- **Evidence Rules Out:** Applicability when `settlement_channel` is platform.  
- **Untested Possibility:** May apply if `settlement_channel` is **direct**.  

---

#### **Check D: Platform payment authorization**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `settlement_channel`: platform  
- **Inferred Rule:** Required when **`settlement_channel` is platform**.  
- **Unresolved Condition:** No evidence for other `settlement_channel` values (e.g., direct).  

---

#### **Check E: Data processing terms**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `data_access`: anonymous  
- **Inferred Rule:** Required when **`data_access` is not "none"** (i.e., anonymous or personal).  
- **Unresolved Condition:** No evidence for `data_access` = "none".  

---

#### **Check F: Onsite staff credentials**  
- **Observation:** Not inspected.  
- **Attributes:**  
  - `onsite_service`: false  
- **Inferred Rule:** **Not required** when `onsite_service` is **false**.  
- **Untested Possibility:** May apply if `onsite_service` is **true**.  

---

### **Procedure for Future Applications**
1. **Check A:** Always inspect, but no rule derived from this data.  
2. **Check B:** Apply if `settlement_region` = domestic **AND** `settlement_channel` = platform.  
3. **Check C:** Skip if `settlement_channel` = platform.  
4. **Check D:** Apply if `settlement_channel` = platform.  
5. **Check E:** Apply if `data_access` ≠ "none".  
6. **Check F:** Skip if `onsite_service` = false.  

**Decision Rule:**  
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any defective finding is observed in applicable checks.  

**Note:** This skill is provisional. Further data is needed to confirm rules for Check A and Check F, and to test edge cases (e.g., `settlement_channel` = direct, `data_access` = none).
