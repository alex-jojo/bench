

**Skill: Sequential Processing with Inspection and Submission**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and required prerequisites.  
2. **Process in Order:** Execute processing steps in the correct sequence, reusing available outputs as inputs. For example:  
   - If the target is `output:treat_core`, first inspect, then call `treat_core`.  
   - If the target is `output:form_core`, ensure `treat_core` is completed before calling `form_core`.  
3. **Submit When Ready:** After all required outputs are generated, submit the work order using `finish_work_order` or `deliver`, depending on the target.  

**Applicability:**  
- **Local Orders:** Submit after completing the named output.  
- **Product/Delivery Orders:** Ensure all acceptance rules (outputs) are met before submission.  

**Unresolved Cases:**  
- If a required prerequisite is missing (e.g., `form_core` without `treat_core`), the order fails.  
- If steps are out of order (e.g., `assemble_unit` before `form_core`), the order may fail due to missing inputs.  

**Examples from Trajectories:**  
- **R01/R02/R03/R04:** Correct sequence of `inspect → process → inspect → submit` succeeded.  
- **R11/R12/R13:** Missing prerequisites (e.g., `form_core` without `treat_core`) caused failure.  
- **R05/R07/R08/R09/R10:** Multi-step processing (e.g., `treat_core → form_core → shape_joint → assemble_unit`) succeeded when ordered correctly.  

**Counterexamples:**  
- **R16/R17/R18:** Attempted `tune_unit` without required steps (e.g., `assemble_unit`) led to failure.  
- **R19/R20:** Submission failed due to incomplete outputs (e.g., `deliver` without all required components).  

**Key Insight:**  
Always inspect first to confirm available resources, then process steps in the correct order, ensuring all prerequisites are met. Submit only when all required outputs are generated.