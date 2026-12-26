---
name: dependency-r12-r20
description: |
  Provisional Skill: **Expand Store/Period Groups and Map Lines for Source Rows**
---

### Provisional Skill: **Expand Store/Period Groups and Map Lines for Source Rows**

#### **Supported Rules**
1. **Prerequisite Expansions**:  
   - To generate `source_rows`, expand `store` and `period` groups first (via `expand_store` and `expand_period`).  
   - These expansions unlock structural data needed for mapping.  
   - *Observation*: In trajectory **R20**, `source_rows` became available after `expand_period` (step 3), confirming this dependency.  

2. **Mapping as a Mandatory Step**:  
   - `map_lines` must be applied after expansions to assign reporting lines to postings, producing `mapped_rows`.  
   - *Observation*: In **R20**, `mapped_rows` were generated (step 4), but `source_rows` were already present in the worksheet. This suggests `map_lines` may not always be required for `source_rows`, but it is critical for downstream outputs like `store_totals`.  

3. **Publication Requirements**:  
   - `source_rows` alone are insufficient for publication if the deliverable requires structured data (e.g., validated mappings or totals).  
   - *Observation*: In **R20**, `source_rows` were present at step 3, but publication failed. This implies additional validation (e.g., `map_lines` or `aggregate`) may be required depending on the deliverable’s exact specifications.  

---

#### **Unresolved Cases**
- **Aggregation Necessity**:  
  - *Untested possibility*: If the deliverable only requires `source_rows`, `aggregate` might be optional.  
  - *Evidence rules out*: In **R20**, `aggregate` was applied but did not resolve the publication failure, suggesting it may not align with the deliverable’s needs.  

- **Dictionary Dependency**:  
  - *Untested possibility*: `load_dictionary` might be optional if the supplier’s batch already contains necessary account mappings.  
  - *Evidence rules out*: In **R20**, `load_dictionary` was required to unlock `dictionary_attached`, which is likely a prerequisite for `map_lines`.  

---

#### **Alternative Explanations**
- The failure in **R20** could stem from incomplete validation of `source_rows` (e.g., missing fields like signed amounts) rather than missing steps.  
- The deliverable might implicitly require `mapped_rows` or `store_totals` alongside `source_rows`, even if not explicitly stated.  

---

#### **Applicability**
- **Always**: Expand `store` and `period` groups, load the dictionary, and map lines to generate `mapped_rows`.  
- **Sometimes**: Aggregate only if the deliverable requires `store_totals`.  
- **Never**: Skip `aggregate` if the deliverable is strictly `source_rows`.  

*Trajectory ID*: R20  
*Observations*: `source_rows` became available after `expand_period`, but publication failed despite `mapped_rows` and `store_totals` being generated.
