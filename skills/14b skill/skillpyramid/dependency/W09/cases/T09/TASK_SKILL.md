# Manufacturing Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing workflow execution for producing and delivering qualified products with strict output dependencies and resource constraints.

## Possible Strategies
Follow sequential processing steps to generate required outputs, validate through inspection, and finalize delivery using patterns for core formation, assembly sequencing, and packaging requirements. Key lessons include:
- Core treatment (treat_core) must precede core formation (form_core)
- Packaging (package_unit) is a mandatory prerequisite for delivery
- Inspection must confirm all outputs before submission
- Work units must be conserved due to limited resources

## Retrieved Lessons
- **sequential-prerequisite-fulfillment-for-product-assembly**: Confirms need for ordered output generation and validation through inspection
- **dependency-w09-r10**: Establishes that treat_core → form_core → calibrate_bench → assemble_unit → tune_unit → package_unit sequence is required for delivery
- **dependency-w09-r20**: Packaging (package_unit) is explicitly required for delivery submission
- **dependency-w09-r05**: Core formation (form_core) and assembly (assemble_unit) are critical for product completion
- **dependency-w09-r03**: Direct activation patterns are valid when single-step outputs are required

## Execution Checklist
1. **Verify starting stock status** through inspection to confirm no prior outputs exist
2. **Execute core treatment** using treat_core to generate output:treat_core
3. **Form core** using form_core (requires output:treat_core as prerequisite)
4. **Calibrate fixture** using calibrate_bench (output:calibrate_bench)
5. **Assemble unit** using assemble_unit (output:assemble_unit)
6. **Tune unit** using tune_unit (output:tune_unit)
7. **Package product** using package_unit (output:package_unit) - mandatory for delivery
8. **Final inspection** to confirm all required outputs are present in available_outputs
9. **Submit for delivery** using deliver tool when all outputs are validated

## Cautions
- Strict order dependency between processing steps to avoid scrapping the workpiece
- Work unit conservation required due to limited resources (24 units available)
- Inspection must confirm all outputs before delivery submission
- Cannot reuse prior operations once completed (single-use processing)
- Packaging (package_unit) is explicitly required for delivery, as demonstrated by prior failed delivery attempts without it
- Starting stock has no pre-existing outputs, so all required processing steps must be executed

Current observations and environment feedback always override this skill.