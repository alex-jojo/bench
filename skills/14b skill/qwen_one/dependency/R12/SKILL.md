

### Reusable Skill: **Targeted Expansion and Publication Workflow**

**Rule:**  
To complete a work order, identify the **required output** (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, etc.) and perform the **minimal sequence of operations** needed to generate it, ensuring prerequisites are met. Publish only when the required output is present.

---

#### **Applicability and Observations:**
1. **Required Output → Targeted Expansion**  
   - For `account_expanded`: Use `expand_account` (R01, R02, R09).  
   - For `store_expanded`: Use `expand_store` (R02, R03, R08).  
   - For `period_expanded`: Use `expand_period` (R03, R05, R08).  
   - For `mapped_rows`: Use `map_lines` **after** `load_dictionary` and `expand_period` (R05, R06, R10).  
   - For `store_totals`: Use `aggregate` **after** `map_lines` and `load_dictionary` (R07, R15).  

2. **Prerequisite Checks**  
   - `load_dictionary` must precede `map_lines` (R05, R06, R10).  
   - `expand_account`/`expand_store`/`expand_period` must be performed before their respective outputs are available (e.g., `source_rows` in R08).  
   - Failing to meet prerequisites (e.g., `expand_store` without `account_index` in R11) results in irreversible failure.

3. **Publication Timing**  
   - Publish **only when the required output is explicitly present** in `available_outputs` (e.g., `account_expanded` in R01, `mapped_rows` in R05).  
   - Premature publication (e.g., R18, R19) or missing required outputs (R15, R20) leads to rejection.

---

#### **Unresolved Alternatives**  
- **Order Flexibility:** Some operations (e.g., `inspect`, `load_dictionary`) can be reordered if prerequisites are met, but `expand_*` operations must precede their outputs.  
- **Resource Constraints:** Work units and call limits may force prioritization of critical steps (e.g., skipping `inspect` in R01–R03).  

---

#### **Counterexamples and Validation**  
- **Success:** R01–R08, R10 follow the rule, achieving publication with minimal calls.  
- **Failure:** R11 (missing `account_index` for `expand_store`), R12 (invalid `load_dictionary` order), R18–R20 (missing required outputs at publication).  

---

**Summary:**  
Always align operations with the required output, respect dependencies, and verify output presence before publishing.