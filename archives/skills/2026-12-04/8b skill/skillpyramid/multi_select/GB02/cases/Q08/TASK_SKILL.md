# Gift Box Packing for Birthday Orders  
  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  
  
## Purpose  
Pack a gift box for orders with `birthday: true` by including mandatory items and sealing the box with exactly one unit of each required item.  
  
## Possible Strategies  
1. Always include Tea (a) and Cookies (b) as base items  
2. Add Birthday card (c) when `birthday` is true  
3. Use Decorative ribbon (e) if `gift_wrap` is true (optional)  
4. Seal the box after confirming all required items are included  
  
## Retrieved Lessons  
- **multi-select-gb02-r20**: Birthday + gift_wrap requires birthday card and shared tea/cookies  
- **multi-select-gb02-r09**: Tea and cookies are always required items  
- **multi-select-gb02-r17**: Birthday attribute directly triggers birthday card inclusion  
  
## Execution Checklist  
- **Verify** `birthday` is true (already confirmed in profile)  
- **Pack** `a` (Tea) - Mandatory base item  
- **Pack** `b` (Cookies) - Mandatory base item  
- **Pack** `c` (Birthday card) - Required for birthday orders  
- **Check** `gift_wrap` is false (no need for ribbon/e)  
- **Confirm** box contains exactly `a`, `b`, and `c`  
- **Seal** box with `seal()` as final action  
  
## Cautions  
- Do not add extra items beyond `a`, `b`, and `c`  
- Ensure no duplicates or omissions in the box  
- Reserve one call for sealing (total 3 pack calls + 1 seal = 4 calls)  
- Verify `gift_wrap` status before adding optional items  
  
Current observations and environment feedback always override this skill.