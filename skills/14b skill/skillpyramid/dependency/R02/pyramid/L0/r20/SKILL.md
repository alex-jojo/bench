---
name: dependency-r02-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Avoid mapping source_rows when the required output is explicitly "source_rows."**  

#### Observations:  
- In trajectory **R20**, the work order required **source_rows** as the deliverable.  
- The agent performed **`map_lines`**, which replaces **source_rows** with **mapped_rows**, leading to a **publication rejection**.  
- **`source_rows`** were present in available outputs after **`expand_account`** (step 3), but were overwritten by **`map_lines`** (step 4), violating the deliverable requirement.  

#### Applicability:  
- If the required output is **source_rows**, **`map_lines`** should be skipped to preserve them.  
- **`expand_account`** and **`expand_store`** may be necessary to unlock **source_rows** (as seen in R20), but **mapping** must be avoided unless the deliverable explicitly requires **mapped_rows**.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Could **`source_rows`** be generated via another tool (e.g., **`expand_account`** or **`expand_store`**) without requiring **`map_lines`**?  
- **Ruled Out**: Using **`map_lines`** when **source_rows** are the required output **directly causes failure**, as seen in R20.  

#### Notes:  
- A single example (R20) cannot confirm an **always**/**never** rule. Alternative explanations (e.g., misconfigured deliverable requirements) remain possible.  
- Future tasks should verify whether **`source_rows`** are inherently present in the base worksheet or require expansions to become accessible.
