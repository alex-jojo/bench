

### Reusable Skill: **Systematic Expansion and Prerequisite-Driven Processing**

#### **Supported Rules**
1. **Inspection First**: Begin with `inspect` to identify missing outputs and available resources.  
   - *Applicability*: All trajectories start with `inspect` to validate prerequisites.  
   - *Counterexamples*: Trajectories like **R11** failed due to skipping inspection, leading to invalid steps.

2. **Expand Outermost Groups First**: Expand `period`, `store`, or `account` groups in sequence, prioritizing outermost groups.  
   - *Applicability*: Trajectories like **R03** (store handoff) expand `period`, `account`, then `store`.  
   - *Counterexamples*: **R13** failed by expanding `store` before `period`, causing a void.

3. **Load Dictionary Before Mapping**: If `mapped_rows` is required, load the dictionary (`load_dictionary`) before `map_lines`.  
   - *Applicability*: **R05** and **R06** use `load_dictionary` before `map_lines`.  
   - *Counterexamples*: **R17** failed by attempting `aggregate` without `load_dictionary`.

4. **Aggregate After Mapping**: For `store_totals`, use `aggregate` after `map_lines` and `load_dictionary`.  
   - *Applicability*: **R07** (store close schedule) follows `map_lines` → `aggregate`.  
   - *Counterexamples*: **R15** failed by skipping `map_lines` before `aggregate`.

5. **Publish Only When All Required Outputs Are Present**: Confirm the required output (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`) is available before `publish`.  
   - *Applicability*: **R01–R08** and **R10** succeed by ensuring prerequisites.  
   - *Counterexamples*: **R18** failed due to missing `store_expanded` before `publish`.

#### **Unresolved Cases**
- **Order of Expansions**: Some trajectories (e.g., **R03**) expand `period`, `account`, then `store`, while others (e.g., **R08**) expand `period`, `account`, then `store`. However, **R13** failed by expanding `store` before `period`, suggesting that the order of expansion depends on the required output's dependencies.  
- **Prerequisite Checks**: Trajectories like **R11** and **R12** failed by applying steps without verifying prerequisites (e.g., `expand_account` without `account_index`). The skill must ensure all prerequisites (e.g., `account_index` for `expand_account`) are met before proceeding.

#### **Skill Summary**
This skill enables efficient processing by systematically inspecting the worksheet, expanding groups in the correct order, loading necessary dictionaries, and mapping lines when required. It avoids redundant steps and ensures prerequisites are met before applying operations, leading to successful publication. Unresolved cases involve determining the exact order of expansions and verifying all dependencies, which may vary based on the required output.