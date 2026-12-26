---
name: dependency-r03-r20
description: |
  Provisional Skill: **Publish When Required Output Is Available**
---

### Provisional Skill: **Publish When Required Output Is Available**

**Supported Rule**:  
If the required deliverable (`source_rows`) becomes available after expanding period groups (`expand_period`), publish immediately without further processing. This is supported by the trajectory where `source_rows` was present in `available_outputs` after **step 3** (expand_period), but the order continued with unnecessary steps (`map_lines`, `aggregate`) before failing publication. The evidence suggests that **publishing earlier** (after step 3) might have succeeded.  

**Applicability**:  
- **Tested Case**: In trajectory **R20**, `source_rows` was available after `expand_period` (step 3), but the order proceeded to `map_lines` and `aggregate`, leading to a failed publication. This implies that **publishing earlier** (after step 3) might have succeeded.  
- **Untested Possibility**: Publishing directly after `expand_period` (when `source_rows` is available) could fulfill the deliverable.  
- **Evidence-Ruled-Out Case**: The trajectory’s failed publication after `aggregate` (step 5) confirms that **aggregation is not required** for the deliverable `source_rows`.

**Unresolved Cases**:  
- The trajectory does not confirm whether `source_rows` alone satisfies the deliverable (e.g., whether additional mapping or indexing is needed).  
- Alternative explanations (e.g., `source_rows` requiring further validation) remain possible, as a single example cannot establish an "always" rule.

**Caveat**:  
This skill assumes that `source_rows` meets the deliverable’s requirements as defined in the work order. Further testing is needed to confirm whether intermediate steps like `map_lines` or `aggregate` are ever necessary for publication.

## Workflow
1. Apply the `expand_period` tool to the worksheet.
2. [reuse skill: index-accounts | when: account index needed | provides: account_index]
3. Confirm `source_rows` is available in `available_outputs`.
4. If `source_rows` is available, publish immediately using the `publish` tool.
5. If `source_rows` is not available, proceed with further processing (e.g., `map_lines`, `aggregate`) as needed.

## Inputs / Expected Context
- Base worksheet with exposed period groups
- `dictionary_attached` already present (from prior `load_dictionary`)
- `account_index` generated via `index_accounts` (if required for downstream steps)

## Verification
Check that `source_rows` is explicitly listed in `available_outputs` after `expand_period` and that publication occurs without unnecessary processing steps.
