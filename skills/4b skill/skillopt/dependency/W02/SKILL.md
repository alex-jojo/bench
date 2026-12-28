

product-luma acceptance rule requires form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → finish_work_order sequence.

assemble_unit requires output:form_core and output:treat_core to be present in available_outputs before processing.

If required_output not in starting_stock, must generate via sequential tool steps matching processing order. If in starting_stock, inspect available_outputs before submission.

### Rule: Product-luma Sequence

form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → finish_work_order

### Rule: Package Unit Prerequisite

package_unit requires assemble_unit and form_core to be available
