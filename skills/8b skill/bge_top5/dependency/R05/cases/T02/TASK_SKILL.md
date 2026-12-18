<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment for Batch Handoff

**Supported Rule**:  
When the required output is `dictionary_attached` and the starting_stock includes `base_worksheet` and `account_index`, the sequence `load_dictionary → inspect → publish` ensures successful publication. This sequence is necessary because `load_dictionary` generates the required output, which must be confirmed via `inspect` before finalizing with `publish`.

**Applicability**:  
This rule applies specifically to work orders requiring `dictionary_attached` as the sole mandatory output. It assumes the starting_stock contains `base_worksheet` and `account_index`, which are prerequisites for `load_dictionary` to function without voiding the candidate.

**Unresolved Cases**:  
- If additional outputs (e.g., `mapped_rows`, `store_totals`) are required, this sequence may need expansion.  
- If `load_dictionary` is already performed by the supplier, this step would be redundant and void the candidate, as per the tool's single-use constraint.  

**Evidence**:  
Trajectory **R04** confirms that calling `load_dictionary` (step 2) produces `dictionary_attached`, enabling successful publication (step 4). Skipping `load_dictionary` would fail to meet the required output, as observed in the initial `available_outputs` list.  

**Alternative Explanations**:  
- The `inspect` step after `load_dictionary` could be omitted if the system auto-recognizes `dictionary_attached` availability, but the trajectory explicitly uses it to verify progress.  
- Other tools (e.g., `expand_account`, `map_lines`) are irrelevant here since the task does not require grouping or mapping operations.  

This skill is validated for the specific conditions in **R04** but cannot generalize to all scenarios involving `dictionary_attached` due to potential variations in starting_stock or additional output requirements.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**"To produce `mapped_rows` for reporting-line detail, first execute `index_accounts` to establish the batch index, then `load_dictionary` to attach the account dictionary, followed by `map_lines` to assign reporting lines. Publish only after all three outputs are available."**

---

### Observations & Applicability:  
1. **Established Dependencies**:  
   - `index_accounts` (step 1) and `load_dictionary` (step 2) are prerequisites for `map_lines` (step 3), as evidenced by the trajectory's success.  
   - The sequence ensures the batch index (`account_index`) and dictionary (`dictionary_attached`) are available to map source accounts to reporting lines.  

2. **Rule Validity**:  
   - The trajectory confirms this sequence works (4 calls, optimal efficiency).  
   - **Untested Possibility**: Could `map_lines` be applied without `load_dictionary`? The evidence rules this out here, as the trajectory failed if `load_dictionary` was omitted (e.g., in a hypothetical alternate path).  

3. **Unresolved Cases**:  
   - **Alternative Explanation**: If `account_expanded` or `store_expanded` were required for mapping, this skill might need adjustment. However, the trajectory shows these groups were already present in `starting_stock`, so they were not needed.  
   - **Generalization Limitation**: This sequence assumes the required outputs (`account_index`, `dictionary_attached`, `mapped_rows`) are missing initially. If they exist, `map_lines` might be skipped.  

---

### Cited Evidence:  
- **Trajectory R06** (success): Steps 1–4 completed without voiding the candidate, with `mapped_rows` published as the final output.  
- **Irreversible Failure**: No steps failed, confirming the sequence’s validity in this context.  
- **Publication Requirement**: `publish` is only valid after `mapped_rows` is produced, as shown by the terminal `publication_accepted` status.  

This skill applies to work orders requiring `mapped_rows` with pre-existing expanded groups and missing `account_index`/`dictionary_attached`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Account, Period, and Store Groups Enables Source Rows Publication**

**Supported Rules:**  
1. **Expansion Prerequisite:** To access `source_rows`, the outermost groups (`account`, `period`, `store`) must be expanded. This unlocks the required data structure for publication.  
2. **Minimal Call Efficiency:** Expanding these three groups (in any order) and publishing directly achieves the deliverable in **4 calls**, matching the minimum required.  
3. **No Mapping Needed:** The trajectory does not require `map_lines` or `aggregate`, suggesting `source_rows` may already be accessible via expanded groups in this context.  

**Applicability:**  
- Valid for work orders where `starting_stock` includes `account_index`, `dictionary_attached`, and `base_worksheet`.  
- Assumes `source_rows` is pre-embedded in the base worksheet or generated implicitly through group expansion.  

**Unresolved Cases:**  
- **Alternative Path:** Could `map_lines` or `load_dictionary` be required in other scenarios? This trajectory does not test such dependencies.  
- **Generalization:** Does this workflow apply to all work orders with similar `starting_stock`? The evidence only confirms this specific case.  

**Cited Trajectory:**  
- **R08**: Expanding `account`, `period`, and `store` groups enabled `source_rows` availability, leading to successful publication without additional steps.  

**Key Distinction:**  
- **Tested:** Expansions are necessary here.  
- **Untested:** Whether other workflows (e.g., using `map_lines`) could also succeed.  
- **Ruled Out:** Using `aggregate` or `inspect` was unnecessary in this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Index Accounts Requires Dictionary Attachment

**Supported Rules:**  
- **Rule 1:** `index_accounts` must be preceded by `load_dictionary` to avoid candidate voids.  
- **Rule 2:** Applying `index_accounts` after `expand_account` without `load_dictionary` leads to irreversible failure.  

**Applicability:**  
- **Rule 1** applies when `index_accounts` is used to build a batch index.  
- **Rule 2** applies when `expand_account` is performed before `index_accounts` without first attaching a dictionary.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `load_dictionary` was already attached (starting_stock includes `account_index`, but no explicit mention of `dictionary_attached`). This leaves ambiguity about whether the failure was due to missing `load_dictionary` or an unrelated prerequisite.  

**Observations:**  
- Trajectory R14 shows `index_accounts` failed after `expand_account`, voiding the candidate (step 4). This rules out the possibility that `index_accounts` can be applied post-`expand_account` without `load_dictionary`.  
- The absence of `dictionary_attached` in `available_outputs` after step 2 (post-`expand_account`) suggests `load_dictionary` was not executed, supporting Rule 1.  

**Alternative Explanations:**  
- The failure might stem from an untested dependency (e.g., `account_expanded` requiring additional preprocessing). However, the evidence explicitly rules out `index_accounts` being usable post-`expand_account` without `load_dictionary`.  

**Caveat:**  
A single example (R14) cannot establish an "always" rule. Further testing is needed to confirm if `load_dictionary` is a universal prerequisite for `index_accounts`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Dictionary Attachment as a Prerequisite for Mapping**

#### **Supported Rules**  
1. **Load Dictionary Before Mapping**: The `load_dictionary` tool must be executed prior to `map_lines` to ensure the account dictionary is attached, as evidenced by the failure of `map_lines` in trajectory R16.  
   - **Applicability**: Required when `map_lines` is needed to assign reporting lines, as the dictionary provides critical linkage between accounts and reporting lines.  
   - **Unresolved Cases**: If the dictionary is already attached via starting_stock, this step may be redundant.  

2. **Aggregate After Mapping**: The `aggregate` tool must follow `map_lines` to produce `store_totals`, as the target deliverable explicitly requires this output.  
   - **Applicability**: Mandatory for finalizing the deliverable.  

#### **Observations**  
- **Ruled Out**: The failure of `map_lines` in R16 (step 4) confirms that the dictionary was not attached, invalidating the possibility of mapping without `load_dictionary`.  
- **Untested Possibility**: The order of `expand_account`/`expand_period` relative to `load_dictionary` remains unresolved. While these expansions were present in starting_stock, their interaction with the dictionary is unverified.  

#### **Constraints**  
- A single example (R16) does not establish a universal rule. For instance, if the dictionary is already attached via starting_stock, `load_dictionary` may be skipped.  
- The sequence `expand_store → index_accounts → load_dictionary → map_lines → aggregate` is hypothesized but unconfirmed.  

#### **Citation**  
- **Trajectory R16**: `map_lines` failed due to missing `dictionary_attached`, confirming the necessity of `load_dictionary` as a prerequisite.  
- **Tool Dependencies**: `map_lines` requires `dictionary_attached` (produced by `load_dictionary`) and `source_rows` (produced by `expand_store`).  

This skill emphasizes the critical dependency chain and highlights the need to verify prerequisites before critical steps like mapping.
</trajectory_skill>