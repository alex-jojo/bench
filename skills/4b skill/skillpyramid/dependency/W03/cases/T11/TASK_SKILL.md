# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a manufacturing workflow to assemble, tune, and package a product using pre-existing core and joint components, then deliver it via the 'deliver' tool.

## Possible Strategies
1. Use pre-existing **treated core** and **activated joint** to assemble the unit.  
2. Tune the assembled unit using the **tune_unit** tool.  
3. Package the tuned unit with the **package_unit** tool.  
4. Submit the finished product for delivery via the **deliver** tool.  

## Retrieved Lessons
- **product-creation-pattern**: Core processing (treated core, formed core) and joint activation are pre-existing, so focus on assembly, tuning, and packaging.  
- **dependency-w03-r08**: Pre-existing **formed core** and **calibrated fixture** eliminate the need for reprocessing.  
- **dependency-w03-r07**: **tune_unit** can be applied directly to the assembled unit without calibration.  

## Execution Checklist
1. **Assemble the unit**:  
   - Use `assemble_unit` with the pre-existing **formed core** and **activated joint**.  
   - Confirm output: `output:assemble_unit`.  

2. **Tune the assembled unit**:  
   - Use `tune_unit` on the assembled unit.  
   - Confirm output: `output:tune_unit`.  

3. **Package the tuned unit**:  
   - Use `package_unit` to prepare the product for delivery.  
   - Confirm output: `output:package_unit`.  

4. **Submit for delivery**:  
   - Use `deliver` to submit the packaged product.  
   - Ensure all required outputs (`output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present.  

## Cautions
- Missing any step (e.g., tuning or packaging) will result in an incomplete product.  
- Ensure all required outputs are generated before submission.  
- No additional steps (e.g., calibration) are needed due to pre-existing components.  
- Use `inspect` to verify intermediate outputs if unsure about state.  

Current observations and environment feedback always override this skill.