---
name: dependency-r06-r16
description: |
  Provisional Skill: Prerequisite Validation for Mapping Operations
---

### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rules:**
- **Mapping Dependency:** `map_lines` requires `account_index` to be completed before execution. The trajectory shows that attempting `map_lines` without first building the account index via `index_accounts` caused irreversible failure (observed in step 4 of R16).
- **Resource Efficiency:** Expanding groups (`expand_store`, `expand_account`, `expand_period`) and attaching dictionaries (`load_dictionary`) are preparatory steps that do not consume work units, making them cost-effective to execute early.

**Applicability:**
- This rule applies when `map_lines` is part of the processing chain. The absence of `account_index` in available outputs (as seen in R16) invalidates `map_lines`, regardless of other prerequisites like `source_rows` or `dictionary_attached`.

**Unresolved Cases:**
- The necessity of `index_accounts` is inferred but not explicitly confirmed by the public interface. While `map_lines` depends on account indexing (implied by its purpose), the tool descriptions do not explicitly state this dependency. Alternative explanations (e.g., `source_rows` alone sufficing) remain possible but are ruled out by the evidence of failure in R16.

**Observations from R16:**
- Step 2: `expand_store` successfully generated `source_rows`, which are required for `map_lines`.
- Step 3: `load_dictionary` completed without issue, indicating dictionary attachment is not a blocker for mapping.
- Step 4: `map_lines` failed immediately, suggesting a missing prerequisite (likely `account_index` from `index_accounts`). This aligns with the hypothesis that indexing is required before mapping.

**Actionable Insight:**
Always verify that `index_accounts` is completed before invoking `map_lines`. This avoids voiding the candidate and ensures the mapping operation can proceed with valid account-to-record links.
