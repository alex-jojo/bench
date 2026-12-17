

### Reusable Skill: **"Process and Publish Based on Required Output"**

#### **Supported Rules**  
1. **Expand Groups First**:  
   - If the required output is a group expansion (e.g., `store_expanded`, `account_expanded`, `period_expanded`), expand the corresponding group immediately.  
   - **Applicability**: Trajectories like R01 (store), R02 (account), R03 (period) follow this rule.  
   - **Counterexamples**: R11 failed due to invalid expansion order (expanding account without prerequisites).  

2. **Load Dictionary Before Mapping**:  
   - If `mapped_rows` or `store_totals` is required, load the dictionary (`load_dictionary`) first.  
   - **Applicability**: R05, R06, R07, R10.  
   - **Unresolved Case**: R17 failed to aggregate after loading the dictionary, suggesting missing prerequisites for aggregation.  

3. **Map Lines After Expansions and Dictionary**:  
   - If `mapped_rows` is required, ensure `account_expanded`, `period_expanded`, and `dictionary_attached` are available.  
   - **Applicability**: R05, R06, R10.  
   - **Counterexamples**: R13 failed to expand period without prior store expansion.  

4. **Aggregate After Mapping**:  
   - If `store_totals` is required, aggregate `mapped_rows` using `aggregate`.  
   - **Applicability**: R07, R10.  
   - **Unresolved Case**: R17 failed due to missing `mapped_rows` before aggregation.  

5. **Publish Only When All Prerequisites Are Met**:  
   - Publish only after the required output is available.  
   - **Applicability**: All successful trajectories (R01–R10, R12–R20).  
   - **Counterexamples**: R11–R16 failed due to missing prerequisites or invalid steps.  

#### **Unresolved Cases**  
- **Order of Expansions**: Some trajectories (e.g., R13, R14) failed due to expanding groups out of order. The skill must infer dependencies (e.g., expand store before period).  
- **Optional Steps**: Trajectories like R04 (dictionary only) and R09 (index only) suggest that steps may be skipped if outputs are already present.  

#### **Implementation Notes**  
- Use `inspect` to check available outputs before applying tools.  
- Prioritize tools that produce required outputs directly (e.g., `expand_store` for `store_expanded`).  
- Avoid redundant steps (e.g., skipping `expand_period` if `period_expanded` is already in starting stock).  

This skill balances efficiency and correctness by prioritizing direct dependencies and avoiding unnecessary operations.