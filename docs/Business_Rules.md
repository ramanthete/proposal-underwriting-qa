# Business Rules – Proposal Form & Underwriting

> Sample rules written for test practice. They follow common Indian life insurance New Business practice, but they are **not** any insurer's actual underwriting guidelines.

## Field validation rules

| ID | Field | Rule | Error message |
| --- | --- | --- | --- |
| FV-01 | Proposer name | 3–50 characters, letters and spaces only | Name must be 3-50 letters and spaces only |
| FV-02 | Date of birth | Age last birthday on the proposal date must be 18–60 | Age at entry must be 18 to 60 years / Enter a valid date of birth |
| FV-03 | Mobile | Exactly 10 digits, first digit 6–9 | Mobile must be 10 digits starting with 6-9 |
| FV-04 | Email | Standard email format (name@domain.tld) | Enter a valid email address |
| FV-05 | PAN | 5 capital letters, 4 digits, 1 capital letter (AAAAA9999A) | PAN must be in format AAAAA9999A |
| FV-06 | Annual income | Greater than 0 | Annual income must be greater than 0 |
| FV-07 | Sum Assured | ₹1,00,000 to ₹1,00,00,000 | Sum Assured must be 1,00,000 to 1,00,00,000 |
| FV-08 | Nominee | Name 3–50 letters/spaces; age 0–100 | Nominee name … / Nominee age must be 0 to 100 |
| FV-09 | Appointee | Mandatory when nominee is under 18; the Appointee field is shown only then | Appointee name is required when nominee is a minor |

All errors are shown together, so the user can fix everything in one go.

## Underwriting rules

| ID | Rule |
| --- | --- |
| UW-01 | **Financial underwriting:** Sum Assured must not exceed a multiple of annual income – 20× for age 18–35, 15× for 36–45, 10× for 46–60. Above this → **Refer to Underwriter**. |
| UW-02 | **Medical limit:** Medicals are required when Sum Assured is above ₹50,00,000 (age 18–35), ₹25,00,000 (36–45) or ₹10,00,000 (46–60). |
| UW-03 | **Smoker rule:** Smokers need medicals when Sum Assured is above ₹25,00,000, whatever their age. |
| UW-04 | **Decision order:** 1) any validation error → **Validation Error**; 2) UW-01 fails → **Refer to Underwriter**; 3) UW-02 or UW-03 applies → **Medicals Required**; 4) otherwise → **Auto-Accept (STP)** (straight-through processing). |

## Decision table

| # | Valid data? | SA ≤ income limit? | Above medical / smoker limit? | Decision |
| --- | --- | --- | --- | --- |
| 1 | No | – | – | Validation Error |
| 2 | Yes | No | – | Refer to Underwriter |
| 3 | Yes | Yes | Yes | Medicals Required |
| 4 | Yes | Yes | No | Auto-Accept (STP) |

## Worked examples (income ₹2,00,000)

| Age | Sum Assured | Check | Decision |
| --- | --- | --- | --- |
| 31 | ₹40,00,000 | 20 × 2,00,000 = 40,00,000 (equal, allowed); below 50L medical limit | Auto-Accept (STP) |
| 31 | ₹40,00,001 | Above 20× income | Refer to Underwriter |
| 36 | ₹30,00,000 | 15× income allowed; above 25L medical limit | Medicals Required |
