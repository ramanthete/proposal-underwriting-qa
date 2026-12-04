"""Single source of truth for all test cases (Proposal Form & Underwriting).
Run the commands in README.md to regenerate the CSV, Excel workbook, RTM and execution report."""

PROJECT = "Proposal Form & Underwriting"
ENGINE = "app/proposal.js"
BUILD = "Proposal Form v1.0"

REQS = {
    "FV-01": "Proposer name", "FV-02": "Age at entry 18-60", "FV-03": "Mobile number", "FV-04": "Email",
    "FV-05": "PAN format", "FV-06": "Annual income", "FV-07": "Sum Assured range", "FV-08": "Nominee details",
    "FV-09": "Appointee for minor nominee", "UW-01": "Income multiple limit", "UW-02": "Medical limit by age",
    "UW-03": "Smoker medical rule", "UW-04": "Decision priority",
}

BASE = dict(name="Rahul Patil", dob="1995-06-15", proposalDate="2026-12-01", mobile="9876543210",
            email="rahul.patil@example.com", pan="ABCDE1234F", income=600000, sumAssured=2500000,
            smoker=False, nomineeName="Sneha Patil", nomineeAge=28, appointeeName="")

MSG = {
    "name": "Name must be 3-50 letters and spaces only", "dobBad": "Enter a valid date of birth",
    "age": "Age at entry must be 18 to 60 years", "mobile": "Mobile must be 10 digits starting with 6-9",
    "email": "Enter a valid email address", "pan": "PAN must be in format AAAAA9999A",
    "income": "Annual income must be greater than 0", "sa": "Sum Assured must be 1,00,000 to 1,00,00,000",
    "nominee": "Nominee name must be 3-50 letters and spaces only", "nomAge": "Nominee age must be 0 to 100",
    "appointee": "Appointee name is required when nominee is a minor",
}

CASES = []


def form(**chg):
    return dict(BASE, **chg)


def steps_for(chg, verify):
    shown = ", ".join(f"{k} = {v!r}" for k, v in chg.items()) if chg else "the default valid values"
    return ["Open app/index.html", f"Enter {shown} (other fields valid defaults)", "Click Submit Proposal", verify]


def V(id, req, title, ttype, prio, chg, errs, module="Field Validation"):
    exp_txt = "No validation error; proposal accepted for underwriting" if not errs else "Error shown: " + " | ".join(f"'{e}'" for e in errs)
    CASES.append(dict(id=id, module=module, req=req, title=title, type=ttype, priority=prio,
                      pre="Proposal form open", steps=steps_for(chg, "Verify validation messages"),
                      expected=exp_txt, fn="validate", args=[form(**chg)], exp=errs, input=chg))


def D(id, req, title, ttype, prio, chg, dec, note=""):
    CASES.append(dict(id=id, module="Underwriting Decision", req=req, title=title, type=ttype, priority=prio,
                      pre="Proposal form open", steps=steps_for(chg, "Verify underwriting decision"),
                      expected=f"Decision = {dec}" + (f" ({note})" if note else ""), fn="decision",
                      args=[form(**chg)], exp=dec, input=chg))


# ---------------- FV-01 Name
V("TC_FV_001", "FV-01", "All fields valid - no validation error", "Positive", "High", {}, [])
V("TC_FV_002", "FV-01", "Name with 2 letters is rejected", "Boundary", "Medium", {"name": "Ra"}, [MSG["name"]])
V("TC_FV_003", "FV-01", "Name with 3 letters is accepted", "Boundary", "Medium", {"name": "Raj"}, [])
V("TC_FV_004", "FV-01", "Name with 51 characters is rejected", "Boundary", "Low", {"name": "A" * 51}, [MSG["name"]])
V("TC_FV_005", "FV-01", "Name with digits is rejected", "Negative", "High", {"name": "Rahul123"}, [MSG["name"]])
V("TC_FV_006", "FV-01", "Name with only spaces is rejected", "Negative", "Medium", {"name": "   "}, [MSG["name"]])
# ---------------- FV-02 Age
CASES.append(dict(id="TC_FV_007", module="Field Validation", req="FV-02", title="Age is 18 on the 18th birthday (age last birthday)",
                  type="Boundary", priority="High", pre="Proposal date 01-12-2026",
                  steps=["Enter DOB 01-12-2008", "Click Submit Proposal", "Verify age at entry"],
                  expected="Age at entry = 18", fn="ageAtEntry", args=["2008-12-01", "2026-12-01"], exp=18, input={"dob": "2008-12-01"}))
CASES.append(dict(id="TC_FV_008", module="Field Validation", req="FV-02", title="Age is 17 one day before the 18th birthday",
                  type="Boundary", priority="High", pre="Proposal date 01-12-2026",
                  steps=["Enter DOB 02-12-2008", "Click Submit Proposal", "Verify age at entry"],
                  expected="Age at entry = 17", fn="ageAtEntry", args=["2008-12-02", "2026-12-01"], exp=17, input={"dob": "2008-12-02"}))
V("TC_FV_009", "FV-02", "Proposer aged 17 is rejected", "Boundary", "High", {"dob": "2008-12-02"}, [MSG["age"]])
V("TC_FV_010", "FV-02", "Proposer aged exactly 60 is accepted", "Boundary", "High", {"dob": "1966-12-01"}, [])
V("TC_FV_011", "FV-02", "Proposer aged 61 is rejected", "Boundary", "High", {"dob": "1965-12-01"}, [MSG["age"]])
V("TC_FV_012", "FV-02", "Blank date of birth is rejected", "Negative", "Medium", {"dob": ""}, [MSG["dobBad"]])
# ---------------- FV-03 Mobile
V("TC_FV_013", "FV-03", "Mobile with 9 digits is rejected", "Boundary", "High", {"mobile": "987654321"}, [MSG["mobile"]])
V("TC_FV_014", "FV-03", "Mobile with 11 digits is rejected", "Boundary", "Medium", {"mobile": "98765432101"}, [MSG["mobile"]])
V("TC_FV_015", "FV-03", "Mobile starting with 5 is rejected", "Negative", "Medium", {"mobile": "5876543210"}, [MSG["mobile"]])
V("TC_FV_016", "FV-03", "Mobile starting with 6 is accepted", "Boundary", "Medium", {"mobile": "6876543210"}, [])
# ---------------- FV-04 Email
V("TC_FV_017", "FV-04", "Email without domain is rejected", "Negative", "Medium", {"email": "rahul.patil@"}, [MSG["email"]])
V("TC_FV_018", "FV-04", "Email without @ is rejected", "Negative", "Medium", {"email": "rahulpatil.example.com"}, [MSG["email"]])
# ---------------- FV-05 PAN
V("TC_FV_019", "FV-05", "PAN in lowercase is rejected", "Negative", "High", {"pan": "abcde1234f"}, [MSG["pan"]])
V("TC_FV_020", "FV-05", "PAN with 9 characters is rejected", "Boundary", "High", {"pan": "ABCD1234F"}, [MSG["pan"]])
V("TC_FV_021", "FV-05", "PAN ending in a digit is rejected", "Negative", "Medium", {"pan": "ABCDE12345"}, [MSG["pan"]])
# ---------------- FV-06 / FV-07
V("TC_FV_022", "FV-06", "Annual income 0 is rejected", "Negative", "High", {"income": 0}, [MSG["income"]])
V("TC_FV_023", "FV-07", "Sum Assured 99,999 is rejected", "Boundary", "High", {"sumAssured": 99999}, [MSG["sa"]])
V("TC_FV_024", "FV-07", "Sum Assured 1,00,000 is accepted", "Boundary", "High", {"sumAssured": 100000}, [])
V("TC_FV_025", "FV-07", "Sum Assured 1,00,00,000 is accepted", "Boundary", "Medium", {"sumAssured": 10000000}, [])
V("TC_FV_026", "FV-07", "Sum Assured 1,00,00,001 is rejected", "Boundary", "Medium", {"sumAssured": 10000001}, [MSG["sa"]])
# ---------------- FV-08 / FV-09 Nominee
V("TC_FV_027", "FV-09", "Minor nominee (17) without appointee is rejected", "Negative", "High", {"nomineeAge": 17}, [MSG["appointee"]])
V("TC_FV_028", "FV-09", "Minor nominee (17) with appointee is accepted", "Positive", "High", {"nomineeAge": 17, "appointeeName": "Suresh Patil"}, [])
V("TC_FV_029", "FV-09", "Nominee aged 18 does not need an appointee", "Boundary", "High", {"nomineeAge": 18}, [])
V("TC_FV_030", "FV-08", "Nominee age 101 is rejected", "Boundary", "Low", {"nomineeAge": 101}, [MSG["nomAge"]])
V("TC_FV_031", "FV-08", "Blank form shows all mandatory field errors together", "Negative", "High",
  {"name": "", "dob": "", "mobile": "", "email": "", "pan": "", "income": 0, "sumAssured": 0, "nomineeName": "", "nomineeAge": None},
  [MSG[k] for k in ["name", "dobBad", "mobile", "email", "pan", "income", "sa", "nominee", "nomAge"]])

# ---------------- Underwriting decision table
D("TC_UW_001", "UW-04", "Valid proposal within all limits is auto-accepted", "Positive", "High", {}, "Auto-Accept (STP)")
D("TC_UW_002", "UW-01", "Age 31: SA exactly 20x income is within limit", "Boundary", "High",
  {"income": 200000, "sumAssured": 4000000}, "Auto-Accept (STP)", "20 x 2,00,000 = 40,00,000")
D("TC_UW_003", "UW-01", "Age 31: SA above 20x income is referred", "Boundary", "High",
  {"income": 200000, "sumAssured": 4000001}, "Refer to Underwriter")
D("TC_UW_004", "UW-01", "Age 36: SA exactly 15x income needs medicals (above 25L medical limit)", "Boundary", "High",
  {"dob": "1990-06-15", "income": 200000, "sumAssured": 3000000}, "Medicals Required")
D("TC_UW_005", "UW-01", "Age 36: SA above 15x income is referred", "Boundary", "High",
  {"dob": "1990-06-15", "income": 200000, "sumAssured": 3000001}, "Refer to Underwriter")
D("TC_UW_006", "UW-01", "Age 46: SA exactly 10x income is auto-accepted", "Boundary", "High",
  {"dob": "1980-06-15", "income": 100000, "sumAssured": 1000000}, "Auto-Accept (STP)")
D("TC_UW_007", "UW-04", "Age 46: SA above 10x income is referred before medical check", "Boundary", "High",
  {"dob": "1980-06-15", "income": 100000, "sumAssured": 1000001}, "Refer to Underwriter", "financial rule checked first")
D("TC_UW_008", "UW-02", "Age 31: SA 50L (medical limit) is auto-accepted", "Boundary", "High",
  {"sumAssured": 5000000}, "Auto-Accept (STP)")
D("TC_UW_009", "UW-02", "Age 31: SA above 50L needs medicals", "Boundary", "High",
  {"sumAssured": 5000001}, "Medicals Required")
D("TC_UW_010", "UW-02", "Age 45: SA 25L (medical limit) is auto-accepted", "Boundary", "High",
  {"dob": "1981-06-15", "sumAssured": 2500000}, "Auto-Accept (STP)")
D("TC_UW_011", "UW-02", "Age 45: SA above 25L needs medicals", "Boundary", "High",
  {"dob": "1981-06-15", "sumAssured": 2500001}, "Medicals Required")
D("TC_UW_012", "UW-02", "Age 46: SA above 10L needs medicals", "Boundary", "High",
  {"dob": "1980-06-15", "sumAssured": 1000001}, "Medicals Required")
D("TC_UW_013", "UW-03", "Smoker with SA 25L is auto-accepted", "Boundary", "High",
  {"smoker": True, "sumAssured": 2500000}, "Auto-Accept (STP)")
D("TC_UW_014", "UW-03", "Smoker with SA above 25L needs medicals", "Boundary", "High",
  {"smoker": True, "sumAssured": 2500001}, "Medicals Required")
D("TC_UW_015", "UW-04", "Invalid PAN stops underwriting with a validation error", "Negative", "High",
  {"pan": "ABCDE1234"}, "Validation Error")

# ---------------- GUI checks (manual, in browser)
for i, (t, s, e) in enumerate([
    ("Appointee field appears when nominee age is below 18", ["Open app/index.html", "Enter Nominee Age = 17"], "Appointee Name field is displayed"),
    ("Appointee field hides when nominee age is changed to 18", ["Enter Nominee Age = 17", "Change Nominee Age to 18"], "Appointee Name field is hidden"),
    ("All error messages are listed together in one red box", ["Clear all fields", "Click Submit Proposal"], "One red box lists every field error"),
    ("Mobile field does not accept more than 12 characters", ["Type 15 digits in Mobile Number"], "Field stops at 12 characters; validation then rejects anything not 10 digits"),
], start=1):
    CASES.append(dict(id=f"TC_UI_{i:03d}", module="GUI", req="FV-09" if i <= 2 else ("FV-08" if i == 3 else "FV-03"), title=t,
                      type="GUI", priority="Medium", pre="Proposal form open in Chrome", steps=s + ["Observe the screen"],
                      expected=e, fn=None, args=None, exp=None, input=None))
