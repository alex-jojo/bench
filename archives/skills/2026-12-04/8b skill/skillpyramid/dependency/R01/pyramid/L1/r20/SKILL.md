---
name: dependency-r01-r20
description: |
  Load the dictionary, expand store and account groups, and publish source_rows using reusable expand-group-publish
---

### Load Dictionary and Expand Groups

**Purpose**  
Load the account dictionary, expand store and account groups, and publish the worksheet to deliver source_rows by reusing the expand-group-publish skill.

**When to Use**  
Use this skill when the deliverable requires expanding store and account groups to unlock source_rows, with no additional mapping or aggregation needed.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The account dictionary must be available for loading.  
- No additional grouping or mapping steps are required for the deliverable.  

**Workflow**  
1. **Load the dictionary**: Attach the account dictionary using `load_dictionary` to enable subsequent operations.  
2. **Expand store**: Use `[reuse skill: expand-group-publish | when: expand store | provides: store_expanded]` to expand the store group and publish.  
3. **Expand account**: Use `[reuse skill: expand-group-publish | when: expand account | provides: account_expanded]` to expand the account group and publish.  
4. **Publish**: Finalize the worksheet with `publish` after both expansions to ensure source_rows is available.  

**Verification**  
- Confirm `store_expanded` and `account_expanded` are in `available_outputs`.  
- Validate `source_rows` is accessible and publication succeeds with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **No Redundancy**: Only use this skill when store and account expansions are required.  
- **Prerequisite Check**: Ensure the dictionary is loaded before group expansions.  
- **Single Publication**: The final `publish` step ensures the deliverable is submitted once after both expansions.  

**Output**  
- The worksheet contains `source_rows` after expanding store and account groups.  
- The deliverable is published successfully with `task_success`: `true` and `publication_accepted`: `true`.
