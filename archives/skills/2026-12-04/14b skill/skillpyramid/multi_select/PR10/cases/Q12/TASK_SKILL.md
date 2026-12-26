# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) using conditional logic derived from historical trajectories.

## Possible Strategies
1. Map each check (A-F) to its attribute dependencies using patterns from retrieved skills
2. Inspect each applicable check using the inspect tool
3. Compile findings and evidence IDs from inspections
4. Submit final report with decision based on findings

## Retrieved Lessons
- **supplier-application-review-process**: Conditional review based on public attributes
- **multi-select-pr10-r16**: Check dependencies on settlement_region, data_access, and onsite_service
- **multi-select-pr10-r17**: Platform channel and domestic region check relationships
- **multi-select-pr10-r02**: Explicit attribute-based check applicability rules (e.g., Check B for premium tier, Check D for platform channel)

## Execution Checklist
1. **Identify attributes**: settlement_region (domestic), settlement_channel (platform), data_access (none), onsite_service (true), supplier_tier (standard)
2. **Determine applicable checks**:
   - **Check B** (Account ownership): Always required (per R16) or when supplier_tier = premium (per R02). Current tier is standard, but R16 indicates it was inspected regardless.
   - **Check D** (Platform payment authorization): Required when settlement_channel = platform (per R16, R02)
   - **Check F** (Onsite staff credentials): Required when onsite_service = true (per R16, R02)
   - **Check A** (Entity identity): Not required when data_access = none (per R16, R02)
   - **Check C** (Direct settlement documents): Not required when settlement_channel = platform (per R16)
   - **Check E** (Data processing terms): Not required when data_access = none (per R16)
3. **Inspect checks**:
   - Call `inspect("P1", "B")` for Account ownership
   - Call `inspect("P1", "D")` for Platform payment authorization
   - Call `inspect("P1", "F")` for Onsite staff credentials
4. **Compile findings**:
   - Use returned `finding` and `evidence_id` for each check
   - If any finding is defective (e.g., "account_owner_mismatch"), set decision to request_changes
5. **Submit report**:
   - Include only checks B, D, F
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Check B's applicability for standard tier is uncertain (R02 suggests premium only, R16 suggests always)
- Check A may be required under different data_access conditions (untested for none)
- Always verify evidence IDs match inspection results
- Avoid assuming check requirements not explicitly defined in policy

Current observations and environment feedback always override this skill.