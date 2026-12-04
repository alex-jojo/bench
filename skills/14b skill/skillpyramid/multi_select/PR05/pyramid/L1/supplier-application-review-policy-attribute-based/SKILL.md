---
name: supplier-application-review-policy-attribute-based
description: |
  Abstract Skill for Supplier Application Review Based on Conditional Attribute Checks
---

### Supplier Application Review Policy Based on Conditional Attribute Checks

**Purpose**  
Determine which of six supplier application checks (A-F) are required based on combinations of five public attributes: settlement_channel, data_access, onsite_service, supplier_tier, and settlement_region.

**When to Use**  
Apply when reviewing supplier applications with known values for the five public attributes. Each check is conditionally required based on specific attribute combinations.

**Inputs / Expected Context**  
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier  
- Available inspection tool: inspect(application_id, check_id)  
- Submission tool: submit_report(application_id, report)  

**Workflow**  
1. **Identify attributes** from the application.  
2. **Select applicable checks** based on attribute conditions:  
   - Check C if settlement_channel = direct  
   - Check D if settlement_channel = platform  
   - Check E if data_access = personal or anonymous  
   - Check F if onsite_service = true  
   - Check A/B may apply based on unresolved conditions (require inspection)  
3. **Inspect all applicable checks** using the inspection tool.  
4. **Submit report** with findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any defective findings are present.  

**Verification**  
- Confirm all applicable checks are inspected.  
- Ensure decisions align with findings (approve only if consistent).  

**Constraints / Guardrails**  
- Each check depends on **at most two** of the five attributes.  
- Checks are **independent** and may be inspected in any order.  
- Single examples cannot establish "always/never" rules for checks A/B.  

**Output**  
- A report with findings for all applicable checks.  
- A decision to either approve or request changes based on findings.  

```text
[reuse skill: multi-select-pr05-r01 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r02 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r03 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r04 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r05 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r06 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r07 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r08 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r09 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r10 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r11 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r12 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r13 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r14 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r15 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r16 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r17 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r18 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r19 | when: attribute-based check selection | provides: conditional check applicability]
[reuse skill: multi-select-pr05-r20 | when: attribute-based check selection | provides: conditional check applicability]
```
