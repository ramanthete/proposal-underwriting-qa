# Defect Reports

The current build (v1.0) passed all executed test cases, so no live defects are open. The entry below is an **illustrative example** showing how a defect in this form would be logged in JIRA.

| Field | Value |
| --- | --- |
| Defect ID | DEF_UW_001 (example) |
| Summary | Smoker with Sum Assured ₹30,00,000 is auto-accepted instead of Medicals Required |
| Module / Requirement | Underwriting Decision / UW-03 |
| Linked Test Case | TC_UW_014 |
| Preconditions | Proposer age 31, income ₹6,00,000, all fields valid |
| Steps to Reproduce | 1. Open the proposal form 2. Select Smoker = Yes 3. Enter Sum Assured 30,00,000 4. Click Submit Proposal |
| Expected Result | Decision = Medicals Required |
| Actual Result | Decision = Auto-Accept (STP) |
| Severity / Priority | Critical / P1 – a high-risk case would be issued without medical underwriting |
| Status | Example – retest TC_UW_013, TC_UW_014 and the full underwriting suite once fixed |
