# Product-Vela Assembly Plan  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a product-vela by validating required components and submitting via finish_work_order.  

## Possible Strategies  
1. Confirm required outputs (treated core, formed core, activated joint, calibrated fixture) are present.  
2. Execute missing operations (e.g., calibrate_bench if not present).  
3. Submit via finish_work_order once all acceptance criteria are met.  

## Retrieved Lessons  
- **dependency-w05-r06**: Product-vela requires `output:form_core`, `output:treat_core`, and `output:calibrate_bench`. Starting stock includes `output:treat_core` and `output:form_core`, but `output:calibrate_bench` must be generated.  
- **dependency-w05-r01**: `output:treat_core` and `output:form_core` are already present in starting stock, confirming no reprocessing is needed for these.  
- **dependency-w05-r04**: `output:activate_joint` is already present, validating joint readiness.  

## Execution Checklist  
1. **Inspect** to confirm availability of `output:treat_core`, `output:form_core`, and `output:activate_joint` from starting stock.  
2. **Run calibrate_bench** if `output:calibrate_bench` is not present (required for product-vela acceptance).  
3. **Submit via finish_work_order** once all required outputs (`output:form_core`, `output:treat_core`, `output:calibrate_bench`, `output:activate_joint`) are available.  

## Cautions  
- Avoid reprocessing existing outputs (e.g., `treat_core`, `form_core`, `activate_joint`) to prevent scrapping the workpiece.  
- Ensure `calibrate_bench` is executed only once, as repeated processing would fail.  
- Verify `finish_work_order` is used for submission, as `deliver` is not applicable for product-vela.  

Current observations and environment feedback always override this skill.