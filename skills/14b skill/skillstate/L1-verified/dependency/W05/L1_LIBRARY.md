# L1 Skill Library

## W05-001

The action 'assemble_unit' was executed in cases R13 and R14, but both resulted in 'candidate_void' due to missing prerequisites. In R13, available_outputs included 'output:activate_joint', 'output:shape_joint', and 'output:treat_core' before the action, yet the required input for 'assemble_unit' (unspecified in tool definition) was absent, leading to no output generation. Similarly, in R14, available_outputs included 'output:calibrate_bench', 'output:form_core', and 'output:treat_core', but 'assemble_unit' failed to produce 'output:assemble_unit' due to missing required inputs. The operation consumed 1 work unit and 1 remaining call in both cases, with 'work_order_ended' set to true. The hypothesis is that 'assemble_unit' requires unmet dependencies (e.g., 'output:form_core' or 'output:activate_joint') not present in the starting_stock or available_outputs, causing the failure despite partial resource availability.

## W05-002

Recognizing that the calibrate_bench operation failed due to a missing prerequisite despite no explicit input requirements, as the starting_stock indicated no prior processing and the tool's output (output:calibrate_bench) was not generated. The work order ended with candidate_void status, consuming 1 work unit and 1 call, and the available_outputs remained unchanged. The hypothesis is that the implicit prerequisite of a pre-condition (e.g., unprocessed workpiece state) was unmet, leading to the operation's failure and termination.

## W05-003

The action 'form_core' with work_order_id 'w01-suite-W05-training-R11' failed with immediate effect 'candidate_void' due to a missing processing prerequisite. Pre-call inventory included 'output:activate_joint' and 'output:shape_joint', but 'output:form_core' was absent. The operation consumed 1 work unit and 1 remaining call, ending the work order. The failure likely stemmed from an unmet input requirement for 'form_core', as no relevant outputs (e.g., 'output:treat_core') were present to satisfy its processing rule. Hypothesis: 'form_core' requires an unprovided input (e.g., 'output:treat_core') or a prior step (e.g., 'treat_core') that was not executed, leading to the voided status.

## W05-004

The failure of `package_unit` stemmed from missing prerequisites, as `available_outputs` lacked `output:assemble_unit` and `output:tune_unit`—both present in successful cases. Cross-feedback confirms these outputs are critical: when available, `package_unit` succeeded (counterexamples). The original failure aligns with this rule, while the absence of these outputs in the initial case caused irreversible voiding. No other prerequisites are evident from the data. The rule remains consistent with all observed outcomes.

## W05-005

The action `shape_joint` was attempted with work_order_id `w01-suite-W05-training-R12`, but failed due to a **missing_processing_prerequisite**. Despite the available_outputs including `output:treat_core` (as per starting_stock) and `output:form_core` (from prior inspection), the operation status became `candidate_void`, marking the work_order as ended and reducing work_units by 1. The failure suggests a prerequisite not met, possibly an unlisted dependency or incomplete prior processing (e.g., `calibrate_bench` or `assemble_unit` not being completed). The immediate effect included `candidate_voided: true`, `work_order_ended: true`, and `remaining_calls: 28`. No new outputs were added, and the required `output:shape_joint` was not produced.

## W05-006

The action 'tune_unit' was executed in both cases R16 and R17, aiming to produce 'output:tune_unit'. However, the operation status was 'candidate_void' in both, attributed to 'missing_processing_prerequisite'. In R16, available_outputs included 'output:treat_core' and 'output:form_core' (as per starting_stock), but the operation failed. In R17, available_outputs included 'output:form_core' and 'output:treat_core', yet the same failure occurred. The prerequisite likely involves an unlisted input required by 'tune_unit', as the provided evidence does not specify its inputs. The failure suggests that 'tune_unit' requires an additional output not present in either case, such as 'output:assemble_unit' (missing in R16) or 'output:calibrate_bench' (missing in R17), or another unaccounted dependency. The immediate effect was 'candidate_void', with work_units and remaining_calls decrementing, and the work_order_ended flag set to true. The hypothesis is that 'tune_unit' requires a prerequisite output not included in the available_stock, leading to the failure despite 'treat_core' and 'form_core' being present.

## W05-007

The action 'activate_joint' successfully produces the output 'output:activate_joint' when called, consuming one work unit and one remaining call. This operation does not require prior outputs, as evidenced by cases where starting_stock included other items (e.g., 'output:form_core', 'output:treat_core') but activation still succeeded. The immediate effect adds 'output:activate_joint' to available_outputs, reduces remaining_calls by 1, and decreases work_units by 1. No prerequisites beyond initial resource availability (work_units ≥ 1, remaining_calls ≥ 1) are required. The hypothesis is that 'activate_joint' is a standalone operation that only depends on sufficient resources, not on prior processing steps.

## W05-008

The action 'assemble_unit' was executed across multiple cases, producing 'output:assemble_unit' by adding it to available_outputs. Prerequisites included initial stock with 'output:activate_joint' (and sometimes others like 'output:form_core' or 'output:treat_core'), though the tool's description does not explicitly list inputs. Immediate effects: 'output:assemble_unit' added, remaining_calls decreased by 1, and work_units decreased by 1. Resource costs were consistent (1 work unit, 1 call). The operation succeeded in all cases, suggesting that the presence of 'output:activate_joint' in starting_stock was sufficient for the tool to execute without failure. Hypothesis: 'assemble_unit' requires only the initial stock as defined in starting_stock, and its success depends on the availability of those pre-established outputs, even if not explicitly stated as inputs in the tool's description.

## W05-009

The action 'calibrate_bench' was executed with no explicit prerequisites, as the tool requires no inputs. It successfully produced 'output:calibrate_bench', added to available_outputs, while consuming 1 work unit and 1 remaining call. All cases confirmed processing_completion, indicating the operation is valid when the workpiece is present. The hypothesis: 'calibrate_bench' requires no inputs and succeeds when executed, adding 'output:calibrate_bench' to inventory, with resource costs of -1 work unit and -1 remaining call.

## W05-010

The action `form_core` requires the presence of `output:treat_core` in the starting stock (confirmed in 5/10 cases) and consumes 1 work unit and 1 remaining call. It successfully produces `output:form_core` in all cases (10/10), adding it to available outputs. Immediate effects include: `output:form_core` added, `work_units` decreased by 1, and `remaining_calls` decreased by 1. Cases with `output:treat_core` in starting stock (R02, R06, R12, R17, R18) consistently saw successful processing, while cases with other starting stocks (e.g., R05 with `output:activate_joint`) also succeeded. The hypothesis: `form_core` succeeds when `output:treat_core` is present and resources are sufficient, regardless of other starting outputs. Failed cases (R12) showed 0 reward but still reported `processing_completed`, suggesting resource depletion or unrelated failure factors.

## W05-011

Packaging the unit requires the presence of pre-activated joints and treated cores, confirmed by consistent addition of 'output:package_unit' across cases. The action consumes one work unit and one call, with no removals. All cases succeeded due to available prerequisites like 'output:activate_joint' and 'output:treat_core' in starting_stock, supporting the hypothesis that these inputs enable packaging completion.

## W05-012

The action `shape_joint` successfully produces `output:shape_joint` by consuming one work unit and one remaining call. It requires no prerequisites beyond the initial workpiece state, as the tool does not depend on prior outputs. The operation is confirmed across all cases, adding `output:shape_joint` to available outputs while decrementing `work_units` and `remaining_calls`. The hypothesis is that `shape_joint` will always succeed when called, provided the workpiece remains unscrapped and the tool is available, with no prior operation conflicts.

## W05-013

The action 'treat_core' was executed with the work_order_id as the argument. It successfully produced the output 'output:treat_core', adding it to available_outputs. The immediate effect included a decrease of 1 work unit and 1 remaining call. Prerequisites were met as no inputs were required for this processing step. The operation status was 'processing_completed' in all cases, confirming the output's addition without failure. Resource costs were consistent across cases, with work_units and remaining_calls each reduced by 1. The hypothesis is that 'treat_core' will always add 'output:treat_core' when called, provided the work_order_id is valid and resources are sufficient.

## W05-014

The `tune_unit` action requires `output:activate_joint` and `output:treat_core` in `available_outputs` to succeed, consuming 1 work unit and 1 call. While `output:form_core` is optionally present in some cases, counterexamples (R08) show inputs present but `output:tune_unit` absent with `candidate_void` status, indicating unobserved prerequisites or resource constraints may affect success. Uncertainty remains about whether missing `output:form_core` (though present in R08) or other factors caused failure, as consistent cases (R07, R09–R20) align with input presence. The rule must account for input necessity but acknowledges unexplained exceptions in some scenarios.

## W05-015

```json
{
  "skill": "The deliver action succeeded when the workpiece met the delivery acceptance criteria, confirmed by publication_accepted status. Prerequisites included the presence of required outputs (e.g., activate_joint, treat_core) in available_outputs before submission. The immediate effect was work_order_ended: true, remaining_calls reduced by 1, and all available_outputs removed from inventory. Resource costs were negligible (no work_units spent). The deliver tool's success depended on prior completion of processing steps that fulfilled the product's required_output (delivered)."
}
```

## W05-016

The action `finish_work_order` was executed with the argument `work_order_id: w01-suite-W05-training-R06`, submitting the product-vela target. Immediate effect: `publication_accepted`, ending the work order. Pre-call inventory included `output:form_core`, `output:treat_core`, and `output:calibrate_bench` (removed post-call). The required_output `product-vela` was accepted, likely relying on `output:form_core` and `output:treat_core` from prior processing. Hypothesis: The submission succeeded because `form_core` and `treat_core` satisfied the product-vela acceptance rule, while `calibrate_bench` was irrelevant or redundant.

## W05-017

The deliver action requires 'package_unit' in available_outputs for acceptance. Counterexamples confirm 'package_unit' presence correlates with 'publication_accepted', while its absence leads to 'publication_rejected'. 'Assemble_unit' is not a prerequisite as it was present in both accepted and rejected cases. The critical condition is the availability of 'package_unit' at submission, with no evidence supporting other outputs as mandatory. Resource usage and call counts align with original reports, but only 'package_unit' is definitively required for delivery acceptance.

## W05-018

The rejection of 'finish_work_order' for 'product-vela' stems from unmet required outputs, as 'product-vela' demands all components in its acceptance rule. The original case lacked 'package_unit' or 'tune_unit', which are likely prerequisites, despite intermediate outputs like 'form_core' and 'treat_core'. The counterexample shows that 'publication_accepted' occurred when 'calibrate_bench' was present but 'assemble_unit' and 'shape_joint' were absent, suggesting 'product-vela' might require specific combinations of outputs. However, the exact prerequisites remain uncertain due to conflicting examples, as the counterexample implies alternative pathways exist. Thus, the failure in the original case likely reflects missing required outputs, but the precise conditions for 'product-vela' acceptance are not fully determined by the provided evidence.
