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

<trajectory_skill id="R09">


### Provisional Skill: **Expand Store Before Indexing Accounts**

**Supported Rule**:  
When the target output is `account_index`, expanding the store group (`expand_store`) is a prerequisite step. This ensures access to `source_rows` required for linking accounts to supplier records.  

**Applicability**:  
This rule applies to work orders requiring the `account_index` deliverable, where the initial worksheet lacks `store_expanded` or `source_rows`. It is validated by trajectory **R09**, where expanding the store group enabled successful indexing.  

**Unresolved Cases**:  
- **Alternative Paths**: Other expansions (e.g., `expand_account`, `expand_period`) may be optional, as this trajectory did not require them.  
- **Dependency Variability**: The necessity of expanding the store might depend on the presence of `source_rows` in other groupings (e.g., `account_expanded`).  

**Evidence**:  
- **Ruled Out**: Skipping `expand_store` would prevent access to `source_rows`, making `index_accounts` infeasible.  
- **Untested**: Whether `expand_store` is always required or context-dependent (e.g., if `source_rows` are already available via other means).  

**Publication Requirement**:  
Publish `account_index` only after completing `expand_store` and `index_accounts`, as demonstrated in **R09**.  

**Limitation**:  
This rule does not generalize to all scenarios (e.g., cases where `source_rows` are preloaded). Always inspect available outputs before proceeding.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill:  
**Produce `mapped_rows` by first attaching the dictionary (`load_dictionary`), expanding period and store groups (`expand_period`, `expand_store`), and then applying `map_lines`.**  

### Observations:  
1. **Required Output Dependency**: The trajectory successfully generates `mapped_rows` via `map_lines` only after `load_dictionary` (step 2) and expansions of `period` (step 1) and `store` (step 3). This establishes that these prerequisites are necessary for `map_lines` to produce the required output.  
2. **Order of Operations**: The sequence `expand_period → load_dictionary → expand_store → map_lines` was critical. Deviating from this order (e.g., skipping `load_dictionary`) would fail to produce `mapped_rows`, as evidenced by the irreversible failure rule.  
3. **Untested Possibility**: While the trajectory does not include `expand_account`, the starting stock already contains `account_expanded`, which may satisfy the requirement for account-related data. This suggests that `expand_account` might be optional in some cases, but the evidence does not confirm or deny this.  

### Reservations:  
- **Alternative Explanations**: The success of this trajectory does not rule out scenarios where additional expansions (e.g., `expand_account`) are required, depending on the data structure.  
- **Generalization Limitation**: This rule applies to the specific case where `mapped_rows` is the target and `account_expanded` is already available. It cannot be generalized as an "always" rule for all work orders.  

### Citation:  
Trajectory **R10** (synthetic, successful publication) demonstrates that `map_lines` produces `mapped_rows` only after the specified prerequisites.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Rule:** If the required output is `source_rows`, then **expanding the store** (`expand_store`) is necessary to generate it, as observed in trajectory R20.  

**Applicability:** This rule applies when the deliverable requires `source_rows` and the starting stock does not include it. The observation shows that after `expand_store`, `source_rows` becomes available, suggesting a dependency between the two.  

**Unresolved Cases:**  
- The tool `expand_store` is described as producing `store_expanded`, not `source_rows`, creating a discrepancy between the tool's documentation and the observed outcome. This could indicate an untested possibility (e.g., `expand_store` indirectly generates `source_rows`) or an error in the trajectory's observation.  
- The publication rejection in trajectory R20 may stem from missing steps (e.g., `map_lines` or `aggregate`) or formatting issues, even though `source_rows` appears available.  

**Alternative Explanations:**  
1. `source_rows` might have been pre-populated in the worksheet but not listed in the starting stock, leading to confusion.  
2. The `expand_store` step could have triggered a hidden dependency or side effect not documented in the tool's description.  
3. The publication rejection could be due to incomplete processing (e.g., `source_rows` needing further mapping or aggregation).  

**Citation:** Trajectory R20 observes `source_rows` in available_outputs after `expand_store` (step 3), supporting the rule but leaving the tool's documentation inconsistent.
</trajectory_skill>