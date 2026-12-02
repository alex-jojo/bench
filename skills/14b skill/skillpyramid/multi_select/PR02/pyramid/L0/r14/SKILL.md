---
name: multi-select-pr02-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From the trajectory **R14**, the following checks are determined to apply based on the **public attributes** and their **first successful inspection rewards**:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Reward `1` in R14 (step 1).  
   - **Observation**: The check was valid and required due to the direct settlement channel.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: Reward `0` in R14 (step 4). The check was **not applicable** because `settlement_channel` was "direct" in this case.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: Reward `1` in R14 (step 3). The check was valid and required due to personal data access.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true AND supplier_tier == "premium"`  
   - **Evidence**: Reward `0` in R14 (step 2). The check was **not applicable** because `supplier_tier` was "standard" (even though `onsite_service` was true).  
   - **Unresolved**: No other data points confirm this rule.

5. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency. The reward was `1` in R14 (step 5), but no public attribute directly explains this (e.g., name matching is not a public attribute).

6. **Check B (Account ownership)**  
   - **Unresolved**: No clear attribute dependency. The reward was `1` in R14 (step 6), but no public attribute (e.g., entity ID matching) is explicitly tied to this check.

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the public attributes:
   - **Check C**: If `settlement_channel == "direct"`, inspect and include in the report.
   - **Check D**: If `settlement_channel == "platform"`, inspect and include in the report.
   - **Check E**: If `data_access == "personal"`, inspect and include in the report.
   - **Check F**: If `onsite_service == true AND supplier_tier == "premium"`, inspect and include in the report.
   - **Check A & B**: No attribute-based rule inferred; inspect but treat as unresolved unless further data is available.

2. **Submit the report** with:
   - All applicable checks (those with reward `1` or confirmed by attributes).
   - Findings and evidence IDs from the first valid inspection.
   - Decision:  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any applicable check is defective.

---

#### **Unresolved Cases**
- **Check A & B**: No attribute-based rule inferred from the single trajectory. Additional data is needed to determine their conditions.
- **Check F**: The rule `onsite_service == true AND supplier_tier == "premium"` is speculative; further data is required to confirm.

---

#### **Example Application**
For the application in **R14**:
- **Applicable checks**: C, E (based on attributes), and possibly A, B (but unresolved).
- **Report**: Include checks C, E, A, and B (as done in the example), but note that A and B require further validation. Decision: `approve` (as in R14), assuming all findings were consistent.
