---
name: dependency-r06-r16
description: |
  Provisional Skill: **Indexing Accounts Before Mapping Lines**
---

### Provisional Skill: **Indexing Accounts Before Mapping Lines**

**Supported Rules:**  
1. **Prerequisite Dependency:** The `map_lines` tool requires the `account_index` output produced by the `index_accounts` tool. Attempting `map_lines` without `account_index` results in a voided candidate (as observed in trajectory R16).  
2. **Order of Operations:** To avoid failure, `index_accounts` must be executed before `map_lines`. This aligns with the tool's purpose of linking source accounts to supplier records, which is critical for mapping.  

**Applicability:**  
- This rule applies when the target deliverable involves mapping original postings to reporting lines (e.g., `mapped_rows` → `store_totals`).  
- It is necessary when the worksheet lacks an `account_index` or when `map_lines` fails due to missing prerequisites.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` succeed without `index_accounts` in alternative configurations (e.g., pre-existing `account_index`)? The evidence in R16 rules out this scenario, as the failure was explicitly tied to missing `account_index`.  
- **Alternative Explanation:** If `map_lines` fails for other reasons (e.g., invalid data), the tool might void the candidate independently of `index_accounts`. However, the trajectory’s failure is explicitly attributed to the absence of `account_index`.  

**Observations Cited:**  
- Trajectory R16: Step 4’s `map_lines` failure coincided with the absence of `account_index` (initially missing outputs included `account_index`).  
- Terminal feedback: The task was scrapped due to the voided candidate, confirming the necessity of `index_accounts` for successful mapping.  

**Note:** This skill does not establish an "always" rule but highlights a critical dependency in this instance. Further testing would validate broader applicability.

## Workflow
1. [reuse skill: direct-group-expansion | when: expanding account group | provides: account_expanded]
2. Apply the `index_accounts` tool to produce `account_index`.
3. Apply the `map_lines` tool using `account_index` to generate `mapped_rows`.
4. Verify `mapped_rows` is available in `available_outputs`.
5. Publish the worksheet if the deliverable is satisfied by `mapped_rows`.

## Constraints / Guardrails
- **Single-use processing**: Applying the expansion tool again after the output is available voids the candidate.
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.
- **No intermediate steps**: This operation bypasses aggregation unless explicitly required by the deliverable.
