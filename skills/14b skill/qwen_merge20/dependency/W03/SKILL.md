

```markdown
# Synthesized Skill: Product Assembly and Delivery Workflow for W03

## Application Procedure
1. **Verify Starting Stock**  
   Confirm which outputs are pre-present in `starting_stock` (e.g., `output:calibrate_bench`, `output:treat_core`, etc.).  
2. **Process Core-Related Steps**  
   - If `output:treat_core` is required:  
     - Execute `treat_core` (no prerequisites).  
   - If `output:form_core` is required:  
     - Ensure `treat_core` is completed first.  
3. **Process Joint-Related Steps**  
   - If `output:activate_joint` is required:  
     - Execute `activate_joint` (no prerequisites).  
   - If `output:shape_joint` is required:  
     - Ensure `activate_joint` is completed first.  
4. **Assemble Unit**  
   - Execute `assemble_unit` after completing `form_core` and `shape_joint`.  
5. **Package Unit**  
   - Execute `package_unit` only after `assemble_unit` is completed.  
6. **Tune Unit (if required)**  
   - Execute `tune_unit` after `calibrate_bench` is present (if not in starting_stock, execute `calibrate_bench` first).  
7. **Submit Based on Target**  
   - For **local output** (e.g., `output:assemble_unit`): Use `finish_work_order`.  
   - For **product delivery**: Ensure `package_unit` is completed, then use `deliver`.  

---

## Conditional Rules
### Prerequisites
- `form_core` → Requires `treat_core` (R11).  
- `shape_joint` → Requires `activate_joint` (R12).  
- `assemble_unit` → Requires `form_core` and `shape_joint` (R13, R14).  
- `package_unit` → Requires `assemble_unit` (R16, R17).  
- `tune_unit` → Requires `calibrate_bench` (R7).  

### Submission Rules
- `finish_work_order` is valid only when all required outputs for the target are available (e.g., `product-luma` requires `form_core`, `shape_joint`, `assemble_unit`).  
- `deliver` is valid only when `package_unit` is completed and all delivery acceptance rules are met (R8).  

### Resource Constraints
- Repeating a completed operation (e.g., `treat_core` after it’s already done) scrapps the workpiece.  
- Use `inspect` to verify available outputs before proceeding.  

---

## Unresolved Cases
1. **Calibration Dependency**  
   - Is `calibrate_bench` a universal prerequisite for `tune_unit` or other steps? (R7, R18)  
   - Could `calibrate_bench` be omitted if starting_stock includes it?  

2. **Product-Solis Acceptance Rule**  
   - What additional outputs (e.g., `assemble_unit`, `package_unit`) are required for `product-solis`? (R18)  

3. **Order Independence**  
   - Can steps like `tune_unit` or `package_unit` be reordered without failure? (R8, R17)  

4. **Alternative Paths**  
   - Are there valid workflows that skip `form_core` or `shape_joint` for specific targets? (R10, R19)  

---

## Notes
- Always prioritize prerequisites (e.g., `treat_core` before `form_core`).  
- Use `inspect` to confirm outputs before submission.  
- Avoid redundant steps (e.g., re-running `treat_core` if already present).  
- If `deliver` fails, verify `package_unit` and all delivery acceptance rules.  
```