

### Reusable Skill: **Target-Driven Processing Workflow**

#### **Supported Rules**  
1. **Identify Required Output**:  
   - Determine the target output (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, etc.) from the work order.  
   - Use the tool that directly produces this output (e.g., `expand_account`, `load_dictionary`, `map_lines`).  

2. **Prerequisite Dependency Chain**:  
   - **For `account_expanded`/`store_expanded`/`period_expanded`**:  
     - Expand the corresponding group (`expand_account`, `expand_store`, `expand_period`) **only if** the base worksheet and required indices (e.g., `account_index`) are available.  
   - **For `dictionary_attached`**:  
     - Use `load_dictionary` **after** ensuring the base worksheet and account index are present.  
   - **For `mapped_rows`**:  
     - Load the dictionary (`load_dictionary`), then map lines (`map_lines`).  
   - **For `store_totals`**:  
     - Map lines (`map_lines`), then aggregate (`aggregate`) with grouping keys (e.g., period, store).  

3. **Inspection Before Action**:  
   - Use `inspect` to verify available outputs and prerequisites before applying tools.  
   - Avoid redundant steps (e.g., expanding unnecessary groups).  

4. **Publish When Ready**:  
   - Submit the worksheet via `publish` **only** after all required outputs are achieved.  

#### **Applicability**  
- **Success Cases**: Trajectories like R01–R10 (e.g., R03, R07) follow this workflow, achieving optimal efficiency (e.g., 1.0 qualified_call_efficiency).  
- **Failure Cases**: Trajectories like R11–R20 fail due to missing prerequisites (e.g., R11 voids `expand_store` without proper indices) or incorrect order (e.g., R17 attempts `aggregate` before `map_lines`).  

#### **Unresolved Alternatives**  
- **Ambiguity in Order**: Some workflows (e.g., R05 vs. R06) require `load_dictionary` and `map_lines` but vary in intermediate steps.  
- **Optional Tools**: `index_accounts` is required for `mapped_rows` but not always listed in tool orders (e.g., R05).  

#### **Key Observations**  
- **Efficiency**: Optimal workflows (e.g., R03, R07) minimize calls by directly targeting required outputs.  
- **Failure Patterns**: Missing prerequisites (e.g., `account_index`) or incorrect tool order (e.g., `aggregate` before `map_lines`) lead to voids or rejections.  

This skill balances dependency resolution and efficiency, ensuring correct tool application while avoiding unnecessary steps.