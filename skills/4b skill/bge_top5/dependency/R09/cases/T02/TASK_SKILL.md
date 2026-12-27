<trajectory_skill id="R05">


**Provisional Skill:**  
The trajectory establishes that loading the account dictionary (`load_dictionary`), expanding the account group (`expand_account`), and applying `map_lines` in sequence produces the required `mapped_rows` output, enabling successful publication (`publish`) without requiring additional expansions (e.g., `expand_period` or `expand_store`).  

**Observed Conditions:**  
- **Confirmed Rule:** `map_lines` directly generates `mapped_rows` when preceded by `load_dictionary` and `expand_account`.  
- **Confirmed Rule:** `load_dictionary` is necessary to attach the account dictionary, as `account_index` is part of the starting stock but requires the dictionary for mapping.  
- **Confirmed Rule:** `expand_account` is required to enable `map_lines`, as `source_rows` are replaced by `mapped_rows` via mapping.  

**Untested Possibility:**  
Could `expand_period` or `expand_store` be required for `map_lines` to function? The trajectory does not include these steps, but the required output (`mapped_rows`) is achieved without them, suggesting they are not strictly necessary for this specific deliverable.  

**Evidence-Ruled-Out Case:**  
The use of `aggregate` (producing `store_totals`) is unnecessary here, as the deliverable requires `mapped_rows`, not aggregated totals. This rules out scenarios where aggregation is implicitly required.  

**Alternative Explanation:**  
The success could theoretically rely on `source_rows` being directly mapped without `expand_account`, but the trajectory explicitly uses `expand_account` to enable the mapping process, confirming its role in the workflow.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The trajectory confirms that assigning reporting lines to source accounts (target: "Deliver the original postings with a reporting line assigned to each source account") is achieved by sequentially applying `index_accounts`, `load_dictionary`, and `map_lines`, followed by `publish`. The required output `mapped_rows` is generated directly via `map_lines` after prerequisite setup.  

**Observed Rules:**  
1. **Prerequisite Order:** `index_accounts` must precede `load_dictionary` (both are required for `map_lines` to function).  
2. **Direct Output:** `map_lines` produces `mapped_rows` without requiring intermediate aggregation or expansion steps (e.g., `aggregate`, `expand_account`).  
3. **Publication Validity:** Successful `publish` confirms the worksheet meets the deliverable criteria, validated by the terminal `task_success: true`.  

**Untested Possibility:**  
Could `expand_store` or `aggregate` be used to indirectly generate `mapped_rows`? The trajectory does not test this, as `map_lines` alone suffices.  

**Evidence-Ruled-Out Possibilities:**  
- `aggregate` is unnecessary here, as the task does not require grouping or summarizing data.  
- `expand_account` or `expand_period` are irrelevant, as the task focuses on mapping lines, not expanding groups.  

**Alternative Explanations:**  
- The order of `index_accounts` and `load_dictionary` could theoretically be reversed, but the trajectory’s success implies either order is valid.  
- `map_lines` might rely on the dictionary attached via `load_dictionary`, but the trajectory’s success confirms this dependency is resolved.  

**Trajectory ID:** R06  
**Key Observations:**  
- `map_lines` directly produces `mapped_rows` (required output).  
- No irreversible failures or voided candidates during processing.  
- Efficient use of resources (4 calls, 7 work units).
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill: Store Close Schedule Processing**  
**Applicable Rules:**  
1. **Dictionary Loading → Mapping → Aggregation → Publication:**  
   - `load_dictionary` must precede `map_lines` to establish account mappings.  
   - `map_lines` must precede `aggregate` to generate mapped rows for grouping.  
   - `aggregate` produces `store_totals`, which is required for publication.  
   - `publish` is triggered only when `store_totals` is available.  

2. **No Expansion Required:**  
   - `expand_account`, `expand_period`, and `expand_store` are unnecessary if `source_rows` and `account_index` are already structured for aggregation.  

**Tested Possibility:**  
- The sequence `load_dictionary → map_lines → aggregate → publish` successfully generates `store_totals` (trajectory ID: **R07**, step 4).  

**Untested Possibility:**  
- Expansions (`expand_account`, `expand_period`, `expand_store`) might be required in other work orders where hierarchical grouping is explicitly needed (e.g., if `source_rows` lack pre-structured accounts).  

**Alternative Explanations:**  
- `index_accounts` could be omitted if `account_index` is already populated via `load_dictionary`.  
- `period_expanded` or `store_expanded` might be required in scenarios with time-based or store-specific filters, but this case relies on pre-structured data.  

**Resolutions:**  
- **Confirmed:** `store_totals` is achieved via `aggregate` when `mapped_rows` and `account_index` are available.  
- **Unresolved:** Whether expansions are universally required depends on data structure, not tool order.  

**Citation:** Trajectory **R07** (steps 1–4) validates the skill.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The `index_accounts` tool can be applied directly after expanding the account group (`expand_account`) to produce the required `account_index` output, which satisfies the deliverable. This is supported by the trajectory where `index_accounts` was executed after `expand_account`, resulting in the successful publication of the worksheet.  

**Observed Conditions:**  
- The `account_index` was generated after `expand_account` was completed.  
- The `publish` action succeeded, confirming the worksheet met the target deliverable.  
- The `load_dictionary` tool was not used, though it is available in the toolset.  

**Tested vs. Untested Possibilities:**  
- **Tested:** `index_accounts` is valid when `account_expanded` is present (as confirmed by the trajectory).  
- **Untested:** Whether `load_dictionary` is required for the `index_accounts` step (the trajectory did not use it, but its absence does not rule it out in other cases).  

**Alternative Explanations:**  
- The success of `publish` could theoretically depend on other outputs (e.g., `mapped_rows` or `store_totals`), but the trajectory explicitly shows `account_index` as the completed required output.  
- The `expand_account` step was necessary to enable `index_accounts`, but alternative expansions (e.g., `expand_period` or `expand_store`) were not attempted in this case.  

**Rules Applied:**  
- `index_accounts` requires `account_expanded` (satisfied in this case).  
- `publish` is triggered when the worksheet meets the deliverable (confirmed by terminal success).  
- Single-use processing: `index_accounts` and `expand_account` were applied once and validated.  

**Unresolved Cases:**  
- The role of `load_dictionary` in this task remains unexplored.  
- Whether alternative expansions (e.g., `expand_period`) could replace `expand_account` for `index_accounts` is untested.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The required output `dictionary_attached` must be explicitly generated by the `load_dictionary` tool before publication. The trajectory's failed publication (step 4) confirms that the dictionary was not attached, as `dictionary_attached` was missing from available outputs at the time of submission.  

**Established Conditions:**  
- The `load_dictionary` tool is necessary to attach the account dictionary.  
- Publication fails if `dictionary_attached` is not present in available outputs.  
- Expanding accounts (`expand_account`) and inspecting the worksheet do not substitute for attaching the dictionary.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could the dictionary be attached via an unlisted tool or implicit process? (e.g., auto-attachment if `base_worksheet` contains it).  
- **Ruled Out:** The `dictionary_attached` output is explicitly required, and no other tool (e.g., `map_lines`, `aggregate`) produces it. The trajectory’s failure confirms the dictionary must be manually attached via `load_dictionary`.  

**Alternative Explanations:**  
- The `base_worksheet` might already contain the dictionary, but the tool `load_dictionary` is required to explicitly attach it to the workbook.  
- The `dictionary_attached` output is not automatically generated, requiring deliberate use of the `load_dictionary` tool.  

**Applicability:**  
This skill applies to work orders requiring a dictionary attachment, where `dictionary_attached` is a required output. Publication cannot proceed without it, regardless of prior worksheet contents.
</trajectory_skill>