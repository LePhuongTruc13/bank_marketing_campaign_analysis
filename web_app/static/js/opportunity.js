function updateOpportunity(result) {

    const opportunityLevel =
        document.getElementById(
            "opportunityLevel"
        );

    const opportunityMessage =
        document.getElementById(
            "opportunityMessage"
        );

    const opportunityDot =
        document.getElementById(
            "opportunityDot"
        );

    opportunityLevel.textContent =
        result.opportunity;

    opportunityMessage.textContent =
        result.opportunity_message;


    opportunityLevel.classList.remove(
        "text-green",
        "text-blue",
        "text-yellow",
        "text-red"
    );

    opportunityDot.classList.remove(
        "green-dot",
        "blue-dot",
        "yellow-dot",
        "red-dot"
    );



    if (result.opportunity === "VERY HIGH") {

        opportunityLevel.classList.add(
            "text-green"
        );

        opportunityDot.classList.add(
            "green-dot"
        );

    }
    else if (result.opportunity === "HIGH") {

        opportunityLevel.classList.add(
            "text-blue"
        );

        opportunityDot.classList.add(
            "blue-dot"
        );

    }
    else if (result.opportunity === "MEDIUM") {

        opportunityLevel.classList.add(
            "text-yellow"
        );

        opportunityDot.classList.add(
            "yellow-dot"
        );

    }
    else {

        opportunityLevel.classList.add(
            "text-red"
        );

        opportunityDot.classList.add(
            "red-dot"
        );

    }

}