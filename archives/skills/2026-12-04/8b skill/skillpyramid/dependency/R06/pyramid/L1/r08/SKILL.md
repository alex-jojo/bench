---
name: dependency-r06-r08
description: |
  Provisional Skill: **Reusing Direct Group Expansion for Source Rows Publication**
---

### Provisional Skill: **Reusing Direct Group Expansion for Source Rows Publication**

#### **Supported Rules**  
1. **Necessity of Group Expansions**:  
   To deliver `source_rows`, the trajectory requires expanding **account**, **period**, and **store** groups via the `direct-group-expansion` skill. These expansions unlock `source_rows` availability, as observed in `available_outputs`.  

2. **Optimal Call Efficiency**:  
   The trajectory uses **4 calls** (3 expansions + publish), matching the minimum required (`minimum_total_calls`: 4). This confirms no redundant steps were performed.  

3. **Precondition Dependency**:  
   The starting_stock includes `account_index` and `dictionary_attached`, which are prerequisites for mapping or indexing. However, these were not explicitly used, suggesting `source_rows` availability depends on the expanded groups rather than direct mapping.  

#### **Unresolved Cases**  
- **Alternative Explanation**: The `source_rows` might require `map_lines` to assign reporting lines, but the trajectory bypassed this step. This could indicate either:  
  - `source_rows` were pre-populated via the base worksheet, or  
  - The `map_lines` tool is unnecessary in this configuration.  
  **Evidence does not rule out either possibility**, as the trajectory succeeded without invoking `map_lines`.  

- **Generalizability**: This rule applies to instances where `source_rows` is the target and `account_index`/`dictionary_attached` are present. However, **other workflows might require additional steps** (e.g., `aggregate` or `map_lines`) depending on data structure.  

#### **Citations**  
- **Trajectory R08**: Expands all three groups via `direct-group-expansion` before publishing, achieving a valid submission with `source_rows` available.  
- **Observation**: The `source_rows` appears in `available_outputs` only after the three expansions, confirming their necessity.  

#### **Applicability**  
This skill is valid for work orders requiring `source_rows` as output, provided the starting_stock includes `account_index` and `dictionary_attached`. It does **not** apply to cases where `source_rows` depends on `map_lines` or other tools not tested here.

## Purpose
Expand account, period, and store groups using the `direct-group-expansion` skill to enable `source_rows` publication.

## When to Use
When the deliverable explicitly requires expanded group outputs (`account_expanded`, `period_expanded`, `store_expanded`) and no derived outputs (e.g., `mapped_rows`, `store_totals`) are needed.

## Inputs / Expected Context
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`, `dictionary_attached` for account expansion).
- A specified group type (account, period, or store) to expand.

## Workflow
1. [reuse skill: direct-group-expansion | when: expand account | provides: account_expanded]
2. [reuse skill: direct-group-expansion | when: expand period | provides: period_expanded]
3. [reuse skill: direct-group-expansion | when: expand store | provides: store_expanded]
4. Publish the worksheet if `source_rows` is available in `available_outputs`.

## Verification
Confirm `account_expanded`, `period_expanded`, and `store_expanded` are present in `available_outputs` and match the required deliverable.

## Constraints / Guardrails
- **Single-use processing**: Reapplying the expansion tool after output is available voids the candidate.
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.
- **No intermediate steps**: This operation bypasses indexing, mapping, or aggregation unless explicitly required by the deliverable.

## Output
The expanded group outputs (`account_expanded`, `period_expanded`, `store_expanded`) directly satisfying the deliverable.
