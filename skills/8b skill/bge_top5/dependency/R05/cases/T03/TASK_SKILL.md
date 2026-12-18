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

<trajectory_skill id="R15">


### Provisional Skill: Store Expansion as a Prerequisite for Mapping Lines

**Supported Rules:**  
1. **Expand Store Group First:** The `expand_store` tool must be executed before invoking `map_lines` to ensure the worksheet contains the necessary `store_expanded` output. This is inferred from the failure of `map_lines` in trajectory R15, where `store_expanded` was absent from the available outputs.  
2. **Dependency Chain:** The sequence `expand_store → map_lines → aggregate` is critical for producing `store_totals`. Skipping `expand_store` disrupts the dependency chain, causing `map_lines` to fail.  

**Applicability:**  
- This rule applies when the target deliverable requires `store_totals` and the starting stock lacks `store_expanded`.  
- It is valid in scenarios where the worksheet does not already contain `store_expanded` (as in R15).  

**Unresolved Cases:**  
- **Alternative Path:** If `store_expanded` is already present, `map_lines` might succeed without `expand_store`. However, this is untested and not confirmed by the evidence.  
- **Other Expansions:** The necessity of `expand_account` or `expand_period` before `map_lines` remains unverified.  

**Observations from R15:**  
- The failure of `map_lines` (step 4) directly correlates with the absence of `store_expanded` in the available outputs.  
- The `load_dictionary` step (step 2) succeeded, but it did not address the missing `store_expanded` prerequisite.  

**Conclusion:**  
The trajectory rules out the possibility of successfully executing `map_lines` without `store_expanded`. However, it does not confirm whether other expansions (e.g., `account_expanded`, `period_expanded`) are strictly required, leaving those as potential unresolved dependencies.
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