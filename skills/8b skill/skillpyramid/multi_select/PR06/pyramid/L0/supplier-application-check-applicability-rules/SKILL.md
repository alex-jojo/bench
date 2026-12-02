---
name: supplier-application-check-applicability-rules
description: |
  Canonical skill defining applicability rules for supplier application checks based on attributes
---

### Supplier Application Check Applicability Rules

#### **Purpose**
Determine which checks (A–F) apply to a supplier application based on five attributes: `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region`. Each check is a Boolean function of at most two attributes.

#### **When to Use**
- When reviewing a supplier application for compliance
- When determining which checks to inspect
- When submitting findings to the review system

#### **Inputs / Expected Context**
- Application attributes: `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, `settlement_region`
- Historical trajectory data (e.g., R01–R20)

#### **Workflow**
1. **Check Applicability**  
   - **Check C (Direct settlement documents)**: Required if `settlement_channel == "direct"`.  
   - **Check D (Platform payment authorization)**: Required if `settlement_channel == "platform"`.  
   - **Check E (Data processing terms)**: Required if `data_access == "personal"`.  
   - **Check F (Onsite staff credentials)**: Required if `onsite_service == true`.  
   - **Check A (Entity identity)**: Always required (no attribute dependency confirmed).  
   - **Check B (Account ownership)**: Always required (no attribute dependency confirmed).  

2. **Inspect Applicable Checks**  
   - Use `inspect(application_id, check_id)` for all applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**  
   - Use `submit_report(application_id, report)` with all applicable checks, findings, and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.  

#### **Verification**
- Confirm applicability by matching attributes to rules.  
- Validate findings against historical trajectories (e.g., R01–R20).  
- Ensure no duplicate checks are included in the report.  

#### **Constraints / Guardrails**
- Rules are inferred from single examples (e.g., R01–R20) and may require further validation.  
- Always inspect checks even if material is defective (e.g., Check B’s mismatch in R05).  
- No attribute interactions are explicitly supported (e.g., `supplier_tier` not tied to any check).  

#### **Output**
- A report with applicable checks, findings, and evidence IDs.  
- Decision: `approve` or `request_changes` based on findings.
