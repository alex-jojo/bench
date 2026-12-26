---
name: multi-select-pr03-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R03)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in R03 (reward=1).  
   - **Attribute Context**: Not directly tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Unresolved Condition**: Requires further data to determine dependency on attributes. May be **always required** or conditionally tied to unobserved factors (e.g., supplier_name vs. credential_name).  

2. **Check B (Account ownership)**  
   - **Observation**: Applied in R03 (reward=1).  
   - **Attribute Context**: Not directly tied to the five public attributes.  
   - **Unresolved Condition**: Similar to Check A; dependency on attributes is unclear. May be **always required** or tied to unobserved entity ID matching rules.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inspected in R03 (reward=0).  
   - **Attribute Context**: **settlement_channel = "direct"**.  
   - **Inference**: **Not required** when `settlement_channel = "direct"`.  
   - **Untested Possibility**: May be required if `settlement_channel = "platform"` (not tested in this case).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in R03.  
   - **Unresolved Condition**: Likely required when `settlement_channel = "platform"` (inverse of Check C).  
   - **Untested Possibility**: Could be required for platform-based settlements.  

5. **Check E (Data processing terms)**  
   - **Observation**: Not inspected in R03.  
   - **Attribute Context**: `data_access = "none"`.  
   - **Inference**: **Not required** when `data_access = "none"`.  
   - **Untested Possibility**: May be required if `data_access = "anonymous"` or `"personal"`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R03.  
   - **Attribute Context**: `onsite_service = false`.  
   - **Inference**: **Not required** when `onsite_service = false`.  
   - **Untested Possibility**: May be required if `onsite_service = true`.  

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - **Check C**: Inspect if `settlement_channel = "platform"`.  
   - **Check D**: Inspect if `settlement_channel = "platform"`.  
   - **Check E**: Inspect if `data_access ≠ "none"`.  
   - **Check F**: Inspect if `onsite_service = true`.  
   - **Check A & B**: Always inspect (unresolved dependency; no attribute-based rule inferred).  

2. **Submit Report**:  
   - Include findings for **all applicable checks** (e.g., Check C if `settlement_channel = "platform"`).  
   - Use `approve` if all findings are consistent; use `request_changes` if any defective material is found.  

---

#### **Unresolved Cases**  
- **Check A & B**: No attribute-based rule inferred. May require additional data or explicit policy clarification.  
- **Check D**: Untested possibility (assumed inverse of Check C).  
- **Check E & F**: Hypothesized rules based on single attribute values; need more examples to confirm.  

**Cited Trajectory**: R03 (step 3 for Check C, reward=0).
