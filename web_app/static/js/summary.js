function updateSummary(result) {

    document.getElementById(
        "summaryAge"
    ).textContent =
        `: ${result.summary.age}`;

    document.getElementById(
        "summaryJob"
    ).textContent =
        `: ${result.summary.job}`;

    document.getElementById(
        "summaryMarital"
    ).textContent =
        `: ${result.summary.marital}`;

    document.getElementById(
        "summaryEducation"
    ).textContent =
        `: ${result.summary.education}`;

    document.getElementById(
        "summaryHousing"
    ).textContent =
        `: ${result.summary.housing}`;

    document.getElementById(
        "summaryLoan"
    ).textContent =
        `: ${result.summary.loan}`;

    document.getElementById(
        "summaryContact"
    ).textContent =
        `: ${result.summary.contact}`;

    document.getElementById(
        "summaryMonth"
    ).textContent =
        `: ${result.summary.month}`;

    document.getElementById(
        "summaryCampaign"
    ).textContent =
        `: ${result.summary.campaign}`;

    document.getElementById(
        "summaryprevious"
    ).textContent =
        `: ${result.summary.previous}`;

    document.getElementById(
        "summaryPoutcome"
    ).textContent =
        `: ${result.summary.poutcome}`;
}                                                                                                                  