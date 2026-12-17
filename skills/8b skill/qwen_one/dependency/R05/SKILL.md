

### Reusable Skill: **Dependency-Driven Output Generation and Publication**

**Supported Rules**  
1. **Prerequisite Check**: Before performing an operation, ensure all dependencies (e.g., `dictionary_attached` for `map_lines`, `source_rows` for `mapped_rows`) are available.  
2. **Order of Expansion**: Expand groups (`account`, `period`, `store`) only if their outputs are required. For example, expand `store` if `store_expanded` is needed, or expand `account` for `account_expanded`.  
3. **Mapping and Aggregation**:  
   - Use `map_lines` after `dictionary_attached` and `source_rows` are available.  
   - Use `aggregate` only after `mapped_rows` is generated.  
4. **Conditional Publishing**: Publish only when the required output (e.g., `store_totals`, `mapped_rows`) is fully materialized.  

**Applicability**  
- **Required Output**: Identify the target output (e.g., `store_expanded`, `dictionary_attached`) and trace its dependencies.  
- **Efficiency**: Prioritize steps that directly contribute to the required output, avoiding redundant expansions (e.g., skip `expand_period` if `period_expanded` is not needed).  
- **Error Handling**: If a step fails (e.g., `expand_period` in R11), re-evaluate prerequisites (e.g., `account_index` or `dictionary_attached`).  

**Unresolved Cases**  
- **Ambiguous Dependency Chains**: For outputs like `store_totals`, the order of `map_lines` and `aggregate` is critical, but some trajectories (e.g., R07) bypass intermediate steps.  
- **Optional Expansions**: Trajectories like R03 and R08 expand multiple groups, but the necessity of each depends on the target output.  

**Example Workflow**  
1. **Inspect** available outputs.  
2. **Load Dictionary** if `dictionary_attached` is required.  
3. **Expand Groups** (e.g., `expand_account`, `expand_store`) in the order dictated by dependencies.  
4. **Map Lines** if `mapped_rows` is needed, ensuring `dictionary_attached` and `source_rows` are present.  
5. **Aggregate** for totals (e.g., `store_totals`) after `mapped_rows`.  
6. **Publish** once the required output is materialized.  

**Key Observations**  
- **Success Cases**: Trajectories with clear dependency chains (e.g., R03, R07) achieve optimal efficiency.  
- **Failure Cases**: Missing prerequisites (e.g., R11) or incorrect order (e.g., R17) lead to errors.  
- **Generalization**: The skill adapts to varying targets by focusing on the required output and its dependencies, ensuring minimal steps and avoiding redundant operations.