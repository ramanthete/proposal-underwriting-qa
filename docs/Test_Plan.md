# Test Plan – Proposal Form & Underwriting

| Item | Detail |
| --- | --- |
| Application under test | Life Insurance Proposal Form v1.0 (`app/`) |
| Reference | [Business_Rules.md](Business_Rules.md) – FV-01 to FV-09, UW-01 to UW-04 |
| Prepared by | Raman Thete |

## 1. Objective
Verify that the New Business proposal form accepts only valid data, shows the correct error messages, and gives the correct underwriting decision (Auto-Accept, Medicals Required, Refer to Underwriter).

## 2. Scope
**In scope:** field-level validation, age-at-entry calculation, nominee/appointee logic, financial and medical underwriting, decision priority, GUI behaviour of the form.
**Out of scope:** premium calculation, payment, document upload, KYC/CKYC, medical report evaluation, performance and security testing.

## 3. Test approach
| Technique | Where it is used |
| --- | --- |
| Boundary value analysis | Age 17/18 and 60/61 (including the day before the 18th birthday); name 2/3/51 characters; mobile 9/10/11 digits; SA ₹99,999 / ₹1,00,000 / ₹1,00,00,000 / ₹1,00,00,001; nominee 17/18; every income multiple and medical limit (exactly at limit vs ₹1 above) |
| Equivalence partitioning | Age bands 18–35 / 36–45 / 46–60; smoker vs non-smoker; valid vs invalid formats |
| Decision table testing | Underwriting outcome from 3 conditions (valid data, income limit, medical/smoker limit) – see the decision table in the business rules |
| Negative testing | Digits in name, lowercase PAN, email without @, blank form |
| GUI testing | Appointee field show/hide, combined error box, field length limit – run in Chromium |

## 4. Entry / exit criteria
**Entry:** rules signed off, form opens in the browser, test data ready.
**Exit:** all planned cases executed, no open Critical/High defects, RTM and execution report published.

## 5. Defect severity
| Severity | Example |
| --- | --- |
| Critical | Wrong underwriting decision (e.g. auto-accepting a case that needs medicals) |
| High | Invalid data accepted (e.g. 17-year-old proposer) |
| Medium | Wrong or missing error message |
| Low | Cosmetic / alignment |

## 6. Deliverables
Test plan, business rules with decision table, 50 test cases (CSV + Excel), RTM, execution report, defect report format.
