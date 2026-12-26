---
name: dependency-r04-r16
description: |
  Provisional Skill: Account Dictionary Attachment for Mapping Lines
---

### Provisional Skill: Account Dictionary Attachment for Mapping Lines

**Supported Rules and Observations:**
- **Necessity of Dictionary Attachment:** The trajectory shows that attempting `map_lines` without prior `load_dictionary` resulted in a voided candidate (step 4). This suggests that attaching the account dictionary (`dictionary_attached`) is a prerequisite for mapping lines, as the operation failed despite having `account_index` and `source_rows` available. The evidence **rules out** the possibility of successfully executing `map_lines` without first attaching the dictionary.
- **Order of Operations:** Expanding the period (`expand_period`) and indexing accounts (`index_accounts`) were successfully executed before the failure. These steps are **not ruled out** as prerequisites for mapping lines, but their sufficiency is untested without dictionary attachment.

**Untested Possibilities:**
- Whether alternative methods (e.g., reordering steps, using different outputs) could bypass the need for `load_dictionary` is **untested**. The failure here does not definitively prove that dictionary attachment is the *only* way to enable `map_lines`.

**Applicability:**
- This rule applies to work orders requiring `mapped_rows` and `store_totals`, where `map_lines` is part of the processing chain. It highlights the interdependence of `load_dictionary` and `map_lines`.

**Unresolved Cases:**
- The trajectory does not confirm whether `load_dictionary` is universally required for `map_lines` or if its necessity depends on other factors (e.g., worksheet configuration). Further testing is needed to validate this dependency. 

**Cited Trajectory:**  
- **R16** (steps 2–4): `expand_period` → `index_accounts` → `map_lines` failed due to missing `dictionary_attached`.
