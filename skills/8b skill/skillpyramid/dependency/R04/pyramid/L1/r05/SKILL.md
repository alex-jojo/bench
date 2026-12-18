---
name: dependency-r04-r05
description: |
  Enable mapping by first ensuring the dictionary is loaded and the period group is expanded via reuse, then generating mapped rows for publication.
---

### Provisional Skill: **Mapping Requires Dictionary and Period Expansion via Reuse**

**Purpose**  
Enable mapping by first ensuring the dictionary is loaded and the period group is expanded, then generating mapped rows for publication.

**When to Use**  
- When the deliverable is `mapped_rows` and `source_rows` are period-grouped but not directly available.  
- When the workflow requires reusing the `expand-group` skill for period expansion.  

**Inputs / Expected Context**  
- A worksheet with `base_worksheet` and `dictionary_attached` as prerequisites.  
- The need to expand the period group to unlock `source_rows` for mapping.  

**Workflow**  
1. **Load the dictionary** (`load_dictionary`) to attach the account dictionary, required for mapping.  
2. **Reuse** `[reuse skill: expand-group | when: period expansion | provides: period_expanded]` to expand the period group, unlocking `source_rows`.  
3. **Map lines** (`map_lines`) using the now-accessible `source_rows` and attached dictionary.  
4. **Publish** the worksheet once `mapped_rows` is generated, fulfilling the deliverable.  

**Verification**  
- Confirm `dictionary_attached` is present before expansion.  
- Validate `period_expanded` is available after reusing `expand-group`.  
- Ensure `mapped_rows` is generated and published as the final output.  

**Constraints / Guardrails**  
- **Dependency on `expand-group`**: This skill assumes the `expand-group` skill is available for period expansion.  
- **Single-step expansion**: The period group must be expandable in isolation; nested expansions are not supported.  
- **Irreversible failure**: Missing prerequisites (e.g., `dictionary_attached`) will terminate the workflow.  

**Output**  
- The `mapped_rows` output, derived from expanded period data and dictionary mapping, ready for publication.
