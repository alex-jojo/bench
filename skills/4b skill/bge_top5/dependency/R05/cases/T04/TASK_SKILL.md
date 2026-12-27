<trajectory_skill id="R03">


**Provisional Skill:**  
Expanding the store group via `expand_store` is required to materialize the store key, as evidenced by the successful publication of the worksheet after this step.  

**Established Conditions:**  
- The `store_expanded` output was achieved by applying `expand_store`, which is the only tool producing this output.  
- The publication succeeded only after `store_expanded` was available, confirming its necessity for the deliverable.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could there be an alternative pathway (e.g., mapping or aggregation) to generate `store_expanded` without expanding the store?  
- **Ruled Out:** The tools explicitly state `expand_store` is the sole producer of `store_expanded`, and no other operation in the trajectory achieved this output.  

**Alternative Explanations:**  
- The store key might have been pre-materialized in the base worksheet, but the trajectory shows `store_expanded` was added via `expand_store`.  
- The success of `publish` depends on `store_expanded` being present, which was only achieved through the expansion step.  

**Applicability:**  
This rule applies to work orders requiring `store_expanded` as a deliverable, where `expand_store` is the mandatory prerequisite. Resolved in trajectory `R03` with 4 calls.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
The trajectory confirms that loading the dictionary (`load_dictionary`), expanding the store (`expand_store`), and applying `map_lines` are sufficient to generate the required output `mapped_rows` for the "Reporting-line detail" work order. The successful publication (`publish`) validates that these steps meet the deliverable criteria when executed in sequence.  

**Observed Rules:**  
- **Necessary Steps:** `load_dictionary` must be applied first to attach the account dictionary, as its absence would prevent `map_lines` from functioning.  
- **Order Dependency:** `expand_store` is required before `map_lines` to ensure `source_rows` and `store_expanded` are available for mapping.  
- **Publication Trigger:** `publish` is valid once `mapped_rows` is produced, as confirmed by the terminal `task_success: true`.  

**Untested Possibility:**  
Expanding an account group (`expand_account`) or period group (`expand_period`) before `map_lines` might also yield `mapped_rows` if those expansions provide the necessary context. However, the trajectory does not test this alternative path, so it remains unverified.  

**Alternative Explanation:**  
The success of the trajectory could rely on the pre-existing `account_expanded` and `period_expanded` outputs, which might have been implicitly available without explicit expansion. This suggests that some grouping expansions might be optional if their outputs are already present in the base worksheet.  

**Applicability:**  
This skill applies to work orders requiring mapping of source accounts to reporting lines, provided the dictionary is loaded and the necessary grouping expansions are available or executed.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The trajectory confirms that **aggregating mapped data** (via `aggregate`) after loading the dictionary and mapping lines is sufficient to produce `store_totals`, which meets the required deliverable. This sequence (load_dictionary → map_lines → aggregate → publish) is validated by the terminal success, as `store_totals` is generated and published without requiring intermediate expansions (e.g., `expand_account`, `expand_period`, or `expand_store`).  

**Evidence-Ruled-Out Possibility:**  
The use of `expand_account`, `expand_period`, or `expand_store` is **not required** in this case. The trajectory did not invoke these tools, and their absence does not interfere with the successful generation of `store_totals`, indicating they are optional for this specific deliverable.  

**Untested Possibility:**  
Whether `index_accounts` (built via `index_accounts`) is necessary for the aggregation step remains unverified. The trajectory successfully achieved the goal without it, but its role in the broader workflow (e.g., linking accounts to supplier records) could still be relevant in other scenarios.  

**Alternative Explanation:**  
The success of the trajectory could alternatively be attributed to the correct order of tools (load_dictionary → map_lines → aggregate) rather than the specific outputs (e.g., `account_expanded` or `period_expanded`). However, the evidence does not exclude the possibility that these expansions might be required in different contexts.
</trajectory_skill>

<trajectory_skill id="R08">


**Provisional Skill:**  
Expanding account, period, and store groups in sequence (via `expand_account`, `expand_period`, `expand_store`) and directly publishing the worksheet is sufficient to meet the deliverable requirements when the starting stock includes `base_worksheet`, `account_index`, and `dictionary_attached`.  

**Observations Establish:**  
- The recorded conditions confirm that expanding these three groups (account, period, store) unlocks the required outputs (`source_rows`, `store_expanded`, etc.) to enable publication.  
- The successful publication (`publication_accepted`) after 4 calls (minimum required) validates that no further processing steps are needed beyond the expansions.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative group expansions (e.g., `expand_period` first, then `expand_store`) also suffice? The trajectory only tested one order, so this remains unverified.  
- **Ruled Out:** Using `map_lines` or `aggregate` before publication would be redundant, as the deliverable requires raw `source_rows` (not aggregated totals or mapped lines).  

**Alternative Explanations:**  
- The success could hypothetically result from a different sequence of expansions (e.g., `expand_store` first), but the trajectory’s steps are the minimal and optimal path.  
- The `publish` tool’s acceptance does not exclude other valid workflows, but the evidence here explicitly rules out unnecessary steps.  

**Trajectory ID:** `R08`  
**Key Rule:** Expansions of account, period, and store groups are prerequisites for publication when the deliverable requires raw source data.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
**Assign Reporting Lines via Sequential Expansion and Mapping**  
- **Established Conditions:**  
  - Expanding the period (`expand_period`) and store (`expand_store`) groups, loading the dictionary (`load_dictionary`), and applying `map_lines` sequentially are sufficient to generate `mapped_rows` (required output).  
  - The trajectory confirms that these steps, when performed in order, result in successful publication (`publish`) with no irreversible failures.  

- **Tested Possibility:**  
  - The sequence `expand_period → load_dictionary → expand_store → map_lines → publish` is validated as effective for producing `mapped_rows` under the given constraints.  

- **Untested Possibility:**  
  - Alternative tool orders (e.g., expanding accounts before periods) might also work, but the evidence does not rule this out. The trajectory’s success does not preclude other valid paths.  

- **Alternative Explanations:**  
  - The success could rely on the dictionary being correctly attached (`dictionary_attached`) and the existing `source_rows` being properly mapped.  
  - The final `publish` step is triggered only when `mapped_rows` is present, which is confirmed by the terminal `task_success`.  

**Applicability:**  
This skill applies to work orders requiring reporting-line assignment, where expanding period/store groups, loading dictionaries, and mapping are prerequisites. The trajectory’s success validates the sequence but does not exclude other valid methods.
</trajectory_skill>