# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by directly activating the assembly station when the treated core is available in starting stock, then submit the completed output.

## Possible Strategies
1. Confirm the presence of `output:treat_core` from starting_stock via `inspect`.
2. Execute `assemble_unit` to generate `output:assemble_unit`.
3. Submit the completed product using `finish_work_order`.

## Retrieved Lessons
- **dependency-w08-r05**: The assembly-station output requires a sequential chain of processing steps, but this skill prioritizes direct activation when prerequisites are met.
- **dependency-w08-r18**: Core preparation (e.g., `form_core`) is critical for assembly, but this skill assumes `form_core` is implicitly satisfied or unnecessary for this target.

## Execution Checklist
1. **Confirm Treated Core Availability**:  
   - Use `inspect` to verify `output:treat_core` is present in starting_stock.  
2. **Execute Assembly**:  
   - Run `assemble_unit` (consumes 1 work unit, remaining: 23).  
3. **Submit Output**:  
   - Use `finish_work_order` to submit `output:assemble_unit` (costs 0 work units).  

## Cautions
- **Prerequisite Assumption**: This skill assumes `form_core` is already available or unnecessary, which may not align with unobserved rules (e.g., `form_core` might be a hidden prerequisite).  
- **Resource Constraints**: Ensure sufficient work units (24 available) and calls (32 remaining) for this 2-step process.  
- **Submission Tool**: Use `finish_work_order` explicitly, as `deliver` may not align with the target’s acceptance rule.  

Current observations and environment feedback always override this skill.