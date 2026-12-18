# Product Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela by sequentially executing core formation, joint shaping, unit assembly, tuning, packaging, and final submission using pre-existing treated/formed cores and activated joints from starting stock.

## Possible Strategies
1. Execute `shape_joint` to generate `output:shape_joint` (required for assembly)
2. Run `assemble_unit` using `output:shape_joint` and `output:activate_joint` from starting stock
3. Perform `calibrate_bench` (independent prerequisite)
4. Apply `tune_unit` to assembled unit
5. Package the tuned unit with `package_unit`
6. Submit final product via `finish_work_order`

## Retrieved Lessons
- **dependency-w05-r08**: Valid sequence includes shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → finish_work_order
- **treat-core-formation**: Reuse `output:treat_core` and `output:form_core` from starting stock
- **dependency-w05-r04**: Ensure `output:shape_joint` is generated before assembly
- **dependency-w05-r05**: Assembly requires shape_joint, treat_core, and form_core outputs

## Execution Checklist
1. **Confirm inputs**:  
   - `output:shape_joint` not present (requires execution)  
   - `output:activate_joint` present (starting stock)  
   - `output:treat_core` and `output:form_core` present (starting stock)  

2. **Execute `shape_joint`**:  
   - Tool: `shape_joint`  
   - Output: `output:shape_joint`  
   - Cost: 1 work unit  

3. **Verify `assemble_unit` prerequisites**:  
   - Check `output:shape_joint` and `output:activate_joint` availability via `inspect`  

4. **Run `assemble_unit`**:  
   - Tool: `assemble_unit`  
   - Output: `output:assemble_unit`  
   - Cost: 2 work units  

5. **Perform `calibrate_bench`**:  
   - Tool: `calibrate_bench`  
   - Output: `output:calibrate_bench`  
   - Cost: 1 work unit  

6. **Apply `tune_unit`**:  
   - Tool: `tune_unit`  
   - Output: `output:tune_unit`  
   - Cost: 1 work unit  

7. **Package with `package_unit`**:  
   - Tool: `package_unit`  
   - Output: `output:package_unit`  
   - Cost: 1 work unit  

8. **Submit via `finish_work_order`**:  
   - Tool: `finish_work_order`  
   - Requires all outputs except `output:treat_core` and `output:form_core` (already in stock)  

## Cautions
- Missing `output:shape_joint` will scrap the workpiece during `assemble_unit`  
- Insufficient work units (total required: 6) will prevent completion  
- Repeating any step after success will scrap the workpiece  
- `inspect` must confirm all outputs before final submission  
Current observations and environment feedback always override this skill.