/*
 * Proposal Form engine - field validation and underwriting decision.
 * Rules: docs/Business_Rules.md (FV-xx field validations, UW-xx underwriting rules).
 * Sample rules for learning/testing only - not any insurer's actual underwriting guidelines.
 */
(function (root) {
  const SA_MIN = 100000, SA_MAX = 10000000;

  // FV-02: age last birthday on the proposal date
  function ageAtEntry(dob, proposalDate) {
    const d = new Date(dob + 'T00:00:00Z'), p = new Date(proposalDate + 'T00:00:00Z');
    if (isNaN(d) || isNaN(p)) return NaN;
    let age = p.getUTCFullYear() - d.getUTCFullYear();
    const m = p.getUTCMonth() - d.getUTCMonth();
    if (m < 0 || (m === 0 && p.getUTCDate() < d.getUTCDate())) age--;
    return age;
  }

  function validate(f) {
    const e = [];
    const name = (f.name || '').trim();
    if (!/^[A-Za-z ]{3,50}$/.test(name)) e.push('Name must be 3-50 letters and spaces only');            // FV-01
    const age = ageAtEntry(f.dob, f.proposalDate);
    if (isNaN(age)) e.push('Enter a valid date of birth');
    else if (age < 18 || age > 60) e.push('Age at entry must be 18 to 60 years');                     // FV-02
    if (!/^[6-9][0-9]{9}$/.test(f.mobile || '')) e.push('Mobile must be 10 digits starting with 6-9'); // FV-03
    if (!/^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$/.test(f.email || '')) e.push('Enter a valid email address'); // FV-04
    if (!/^[A-Z]{5}[0-9]{4}[A-Z]$/.test(f.pan || '')) e.push('PAN must be in format AAAAA9999A');      // FV-05
    if (!(f.income > 0)) e.push('Annual income must be greater than 0');                               // FV-06
    if (!(f.sumAssured >= SA_MIN && f.sumAssured <= SA_MAX)) e.push('Sum Assured must be 1,00,000 to 1,00,00,000'); // FV-07
    if (!/^[A-Za-z ]{3,50}$/.test((f.nomineeName || '').trim())) e.push('Nominee name must be 3-50 letters and spaces only'); // FV-08
    if (!(Number.isInteger(f.nomineeAge) && f.nomineeAge >= 0 && f.nomineeAge <= 100)) e.push('Nominee age must be 0 to 100');
    else if (f.nomineeAge < 18 && !/^[A-Za-z ]{3,50}$/.test((f.appointeeName || '').trim()))
      e.push('Appointee name is required when nominee is a minor');                                    // FV-09
    return e;
  }

  // UW-01: maximum Sum Assured as a multiple of annual income, by age band
  function incomeMultiple(age) { return age <= 35 ? 20 : age <= 45 ? 15 : 10; }

  // UW-02: medical examination limit by age band
  function medicalLimit(age) { return age <= 35 ? 5000000 : age <= 45 ? 2500000 : 1000000; }

  // UW-04: final decision
  function decision(f) {
    if (validate(f).length) return 'Validation Error';
    const age = ageAtEntry(f.dob, f.proposalDate);
    if (f.sumAssured > f.income * incomeMultiple(age)) return 'Refer to Underwriter';
    const medical = f.sumAssured > medicalLimit(age) || (f.smoker === true && f.sumAssured > 2500000); // UW-02, UW-03
    return medical ? 'Medicals Required' : 'Auto-Accept (STP)';
  }

  const api = { SA_MIN, SA_MAX, ageAtEntry, validate, incomeMultiple, medicalLimit, decision };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Proposal = api;
})(this);
