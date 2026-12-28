---
name: dependency-r11-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `account_index` must be explicitly generated via the `index_accounts` tool to satisfy the work order's deliverable. Observations confirm that the trajectory failed to apply `index_accounts`, leaving `account_index` unproduced, which rules out publication.  

**Established Conditions:**  
- The `publish` action was rejected because `account_index` (required output) was not present in the worksheet.  
- The `index_accounts` tool is the sole mechanism to produce `account_index` (no alternative tools or workflows are described in the public interface).  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `account_index` be inferred from existing data (e.g., `account_expanded` or `source_rows`) without explicitly calling `index_accounts`? The tools and observations do not support this, but the public interface does not confirm or deny it.  
- **Ruled Out:** The `account_index` cannot be generated through non-`index_accounts` means, as no other tool produces it (e.g., `aggregate` produces `store_totals`, `map_lines` produces `mapped_rows`, etc.).  

**Alternative Explanations:**  
- The rejection could stem from missing prerequisites (e.g., `dictionary_attached` or `source_rows`), but the trajectory’s `available_outputs` include `source_rows`.  
- The `publish` failure might also reflect a misalignment between the worksheet’s state and the work order’s requirements, but the core issue remains the absence of `account_index`.  

**Applicability:**  
This skill applies to work orders requiring `account_index` as a deliverable, where `index_accounts` must be explicitly called to generate it.
