<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule**:  
When the deliverable requires an `account_index` and the worksheet already includes `dictionary_attached` in starting_stock, applying `index_accounts` directly produces the required output without needing prior expansions (e.g., `expand_account`, `expand_store`). This avoids unnecessary steps like mapping or aggregation.

**Applicability**:  
- **Established by**: Trajectory R04 (steps 2–4). The `index_accounts` tool generated `account_index` immediately, bypassing expansions and mapping. Publication succeeded after this single processing step.  
- **Prerequisites**: `dictionary_attached` must be preloaded (as in starting_stock), and no group expansions are required for the account index operation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Expansions (`expand_account`, etc.) or mapping (`map_lines`) are unnecessary here. The evidence shows they were omitted without failure.  
- **Untested**: Whether `index_accounts` would require additional prerequisites (e.g., `source_rows`) if `dictionary_attached` were missing or incomplete.  

**Limitations**:  
- This rule applies only to work orders where `dictionary_attached` is already present and the deliverable is strictly `account_index`. Other cases (e.g., needing grouped totals or nested expansions) may require different sequences.  
- A single example cannot confirm this is universally applicable; alternative workflows (e.g., involving expansions) remain plausible in other contexts.  

**Cited Evidence**:  
- Trajectory R04: `index_accounts` produced `account_index` directly, followed by successful publication (step 4). No expansions or mappings were needed.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Map Lines After Dictionary and Indexing**

**Supported Rules**  
- When the required output is `mapped_rows`, **load_dictionary** and **index_accounts** must be completed before **map_lines**.  
- **Publish** is valid only after `mapped_rows` is generated and all prerequisites are met.  

**Applicability**  
This sequence was confirmed in trajectory **R06**, where:  
1. `load_dictionary` attached the account dictionary (prerequisite for indexing).  
2. `index_accounts` created `account_index` (prerequisite for mapping).  
3. `map_lines` produced `mapped_rows` (fulfilling the deliverable).  
4. `publish` succeeded with no remaining errors.  

**Unresolved Cases**  
- **Untested Possibility**: Could `expand_account` or `expand_store` be required if the worksheet lacks exposed groups? (Not tested here, as `account_expanded`/`store_expanded` were already in starting_stock.)  
- **Evidence Rules Out**: Directly calling `map_lines` without `load_dictionary` or `index_accounts` would fail (as observed in other cases where prerequisites are missing).  

**Alternative Explanations**  
- The order of `load_dictionary` and `index_accounts` might be reversed if the dictionary is not strictly needed for indexing (not confirmed here).  
- If `mapped_rows` were already present in starting_stock, skipping steps 1–3 would be valid.  

**Cited Evidence**  
- Trajectory **R06** steps 1–4, where the sequence succeeded with 4 optimal calls.  
- Terminal outcome: `task_success` with `correct_submission` and `necessary_output_process_score=1.0`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment via Load Dictionary

**Supported Rule:**  
When the deliverable requires attaching the account dictionary (`dictionary_attached`), applying the `load_dictionary` tool directly achieves this output. Observations from trajectory **R09** confirm that executing `load_dictionary` produced `dictionary_attached` (step 3), enabling successful publication (step 4). This establishes that `load_dictionary` is a valid and efficient method for this task.

**Applicability:**  
This rule applies when the worksheet lacks `dictionary_attached` and the task explicitly requires attaching the account dictionary. The trajectory shows no conflicts with this approach, and no prerequisites for `load_dictionary` were unmet in this case.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory does not require operations like `index_accounts` or `map_lines` for this task, as they were not executed and the deliverable was achieved without them. However, these tools remain untested in this context and could be relevant in other scenarios.  
- **Untested Alternatives:** Other methods of attaching the dictionary (e.g., via intermediate steps like `expand_account` or external dependencies) are not confirmed by this evidence. The trajectory does not rule them out but also does not validate their necessity here.

**Unresolved Cases:**  
A single example (R09) cannot confirm that `load_dictionary` is the *only* valid method. Alternative workflows (e.g., combining `index_accounts` with `load_dictionary`) might exist but were not explored in this instance. Future tasks should test whether other tools or sequences could also achieve `dictionary_attached`.  

**Cited Evidence:**  
- Trajectory **R09** steps 3 and 4 show `load_dictionary` produces `dictionary_attached` and enables publication.  
- Initial missing outputs included `dictionary_attached`, which was resolved by this action.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Account Index Prerequisite**

**Supported Rule:**  
To generate the `account_index` output, the **account dictionary must be attached** (`dictionary_attached`) **before** invoking `index_accounts`. This is evidenced by the failure in trajectory **R12**, where `index_accounts` was called without first using `load_dictionary`, leading to irreversible voiding of the candidate.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` must precede `index_accounts`.  
- **Context:** The work order targets `account_index`, which depends on the account dictionary for mapping source accounts to supplier keys.  
- **Observations:** In R12, `dictionary_attached` was missing when `index_accounts` was executed, causing failure.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `index_accounts` can be applied without `dictionary_attached` (e.g., R12 confirms this leads to voiding).  
- **Untested:** Whether `expand_period` or other expansions are required for `index_accounts` (initial stock already included `period_expanded`, so no evidence of necessity).  

**Alternative Explanations:**  
- The failure in R12 might also involve missing `source_rows` or `account_expanded`, but these were present in the available outputs (step 3). The critical missing link was `dictionary_attached`.  

**Trajectory Reference:**  
- **R12** (steps 1–4): `load_dictionary` was not called before `index_accounts`, causing voiding.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Prerequisite Order for Dictionary Attachment**

**Observations:**  
In trajectory R14, attempting `load_dictionary` immediately after inspecting and expanding the period group caused the candidate to be voided. The system's feedback indicates that this step violated a dependency chain, as `load_dictionary` likely required prior expansions (e.g., `expand_account` or `expand_store`) or mapping steps to be completed first. The starting_stock already included `dictionary_attached`, suggesting redundancy in the action, but the system treated it as invalid due to missing prerequisites.

**Supported Rules:**  
- **Untested Possibility:** If `load_dictionary` were deferred until after expanding account/store groups and mapping lines, it might succeed.  
- **Evidence-Ruled-Out Case:** Applying `load_dictionary` without completing prior expansions or mapping steps is invalid in this context.  

**Unresolved Cases:**  
- Whether `load_dictionary` could be valid in workflows without prior expansions (e.g., if the dictionary is self-contained).  
- If `dictionary_attached` in starting_stock is sufficient to bypass `load_dictionary`, but the system still enforces sequential dependencies.  

**Applicability:**  
This skill applies to tasks requiring dictionary attachment after group expansions. Avoid `load_dictionary` until after `expand_account`, `expand_store`, or `map_lines` are completed.  

**Cited Trajectory:** R14 (step 4: `load_dictionary` voided the candidate).
</trajectory_skill>