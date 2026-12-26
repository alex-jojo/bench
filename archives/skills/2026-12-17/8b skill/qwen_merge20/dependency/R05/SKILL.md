

```markdown
# Markdown Skill: Work Order Processing Guide

## Application Procedure
1. **Identify Required Output**: Determine the deliverable from the work order (e.g., `account_expanded`, `mapped_rows`, `store_totals`, etc.).  
2. **Inspect Initial State**: Use `inspect` to check `available_outputs`, `starting_stock`, and remaining work units.  
3. **Execute Prerequisites**: Perform required tools in the correct sequence to generate prerequisites (e.g., expansions, dictionary, mappings).  
4. **Validate Output**: Confirm the required output is available via `inspect`.  
5. **Publish**: Use `publish` only when the worksheet meets the deliverable.  

---

## Conditional Rules

### **Rule 1: Direct Expansion for Deliverables**
- **If** the target is `account_expanded`, `period_expanded`, or `store_expanded`:  
  - Execute `expand_account`, `expand_period`, or `expand_store` respectively.  
  - **Exception**: If `store_expanded` is required, ensure `expand_store` is called **before** `map_lines` (R15).  
  - **Unresolved**: Expanding multiple groups (e.g., `store` and `period`) may be optional in some contexts.  

### **Rule 2: Dictionary Attachment**
- **If** the target is `dictionary_attached`:  
  - Call `load_dictionary` **after** expanding all exposed groups (`account_expanded`, `period_expanded`, `store_expanded`) (R12).  
  - **Exception**: If `dictionary_attached` is already in `starting_stock`, skip this step.  
  - **Failure Consequence**: Missing `dictionary_attached` voids `map_lines` (R16).  

### **Rule 3: Mapping Lines**
- **If** the target is `mapped_rows`:  
  - Sequence: `load_dictionary` → `expand_period` → `expand_store` → `map_lines` (R10).  
  - **Exception**: If `account_expanded` is already present, skip `expand_account` (R10).  
  - **Failure Consequence**: Missing prerequisites (e.g., `dictionary_attached`, `store_expanded`) voids `map_lines` (R15).  

### **Rule 4: Aggregation for Totals**
- **If** the target is `store_totals`:  
  - Sequence: `load_dictionary` → `map_lines` → `aggregate` (R07).  
  - **Exception**: If `mapped_rows` is already available, skip `map_lines`.  
  - **Failure Consequence**: Premature `aggregate` use voids the candidate (R17).  

### **Rule 5: Source Rows Availability**
- **If** the target is `source_rows`:  
  - Expand `store` (`expand_store`) to unlock the output (R08).  
  - **Unresolved**: Tool `expand_store` may indirectly generate `source_rows`, conflicting with its documented output (`store_expanded`) (R20).  

### **Rule 6: Publication Conditions**
- **If** the required output is explicitly listed (e.g., `account_expanded`), publication can proceed immediately (R01).  
- **If** the required output is an intermediate step (e.g., `mapped_rows`), ensure all prerequisites are met before `publish` (R06).  
- **Exception**: Extra `inspect` steps are optional but do not invalidate deliverables (R01).  

---

## Unresolved Cases
1. **Order of Expansions**: If multiple groups (e.g., `store`, `period`) are required, the sequence may affect efficiency (R02, R13).  
2. **Dictionary Dependency**: Whether `load_dictionary` is always required for `map_lines` or if it can be skipped if the dictionary is pre-attached (R19).  
3. **Aggregate Necessity**: Whether `aggregate` is strictly required for `store_totals` or if it can be omitted in some contexts (R17).  
4. **Tool Documentation Discrepancies**: `expand_store` may generate `source_rows` despite its documented output of `store_expanded` (R20).  
5. **Prerequisite Overlap**: If `account_expanded` or `period_expanded` are already present in `starting_stock`, their expansion may be optional (R09).  

---

## Notes
- **Single-Use Constraint**: Applying a tool already performed by the supplier or during this order voids the candidate (R01).  
- **Resource Limits**: Work units are finite; prioritize critical steps (e.g., `map_lines`, `aggregate`) to avoid voids (R17).  
- **Generalization Limitation**: Rules are derived from specific instances (e.g., R01–R20) and may not apply universally.  
``` 

This skill synthesizes overlapping guidance into executable steps, preserves distinct cases, and highlights unresolved dependencies while adhering to the task constraints.