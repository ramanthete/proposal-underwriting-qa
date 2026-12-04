# Life Insurance Proposal Form – Validation & Underwriting Test Suite

A manual testing project for the **New Business proposal stage** of life insurance: proposer details, nominee and appointee, and the underwriting decision on whether a proposal is **auto-accepted (STP)**, needs **medicals**, or is **referred to an underwriter**.

It shows field-level validation testing, **decision table testing** and GUI testing on a working proposal form.

![Tests](https://img.shields.io/badge/test%20cases-50-1f3864) ![Executed](https://img.shields.io/badge/executed-50%20passed-2e7d32) ![Rules](https://img.shields.io/badge/requirements-13%2F13%20covered-1f3864)

## What's inside

| Deliverable | File |
| --- | --- |
| Business rules + underwriting decision table | [docs/Business_Rules.md](docs/Business_Rules.md) |
| Test plan | [docs/Test_Plan.md](docs/Test_Plan.md) |
| Test cases – Excel (Test Cases, RTM, Summary sheets) | [test-cases/Proposal_Form_Underwriting_Test_Cases.xlsx](test-cases/Proposal_Form_Underwriting_Test_Cases.xlsx) |
| Test cases – CSV | [test-cases/Test_Cases.csv](test-cases/Test_Cases.csv) |
| Requirement Traceability Matrix | [docs/RTM.md](docs/RTM.md) |
| Test execution report | [test-execution/Execution_Report.md](test-execution/Execution_Report.md) |
| Defect report format | [defects/Defect_Report_Template.md](defects/Defect_Report_Template.md) |
| Application under test | [app/index.html](app/index.html) |

## Coverage

| Area | Requirements | Test cases | Key checks |
| --- | --- | --- | --- |
| Field validation | FV-01 – FV-09 | 31 | Name, age at entry 18–60 (incl. day before 18th birthday), mobile, email, PAN format, income, SA range, nominee / appointee |
| Underwriting decision | UW-01 – UW-04 | 15 | Income multiple 20× / 15× / 10× by age, medical limits by age, smoker rule, decision priority |
| GUI | FV-03, FV-08, FV-09 | 4 | Appointee field show/hide, combined error box, field length limit (run in Chromium) |

**Techniques used:** boundary value analysis, equivalence partitioning, decision table testing, negative testing, GUI testing, RTM.

## Run it

**Manual testing:** open `app/index.html` in a browser, enter the test data from a test case, click **Submit Proposal** and compare with the expected result.

**Re-run all cases** (Node.js and Python 3 needed):

```bash
pip install openpyxl playwright && playwright install chromium
python tools/build.py --export          # export executable test cases
node test-execution/run.js              # validation + underwriting cases
python test-execution/ui_check.py       # GUI cases in a real browser
python tools/build.py --report          # rebuild CSV, Excel, RTM and execution report
```

## Related projects

- [Life Insurance Policy Servicing – QA Test Suite](https://github.com/ramanthete/life-insurance-qa-test-suite)
- [Premium Billing & Revival – QA Test Suite](https://github.com/ramanthete/premium-billing-revival-qa)

## About me

**Raman Thete** – Software Test Engineer with 2+ years of experience testing life insurance applications on Life Asia (AS400).
📧 ramanthete77@gmail.com

---

*All rules, names and data in this repository are sample values written for this portfolio. They do not contain any employer's confidential data, underwriting guidelines or system details.*
