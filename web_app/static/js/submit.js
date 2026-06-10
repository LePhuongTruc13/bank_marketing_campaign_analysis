document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector(".input-form");

    form.addEventListener("submit", async function (event) {

        event.preventDefault();

        let missingFields = [];
        let firstInvalidField = null;

        // ================= CHECK INPUT =================

        const inputs = form.querySelectorAll("input");

        inputs.forEach(input => {

            if (input.value.trim() === "") {

                const label =
                    input.closest(".form-group")
                         .querySelector("label")
                         .innerText;

                missingFields.push(label);

                if (!firstInvalidField) {
                    firstInvalidField = input;
                }
            }
        });

        // ================= CHECK SELECT =================

        const selects = form.querySelectorAll("select");

        selects.forEach(select => {

            if (
                select.value === "" ||
                select.value === null
            ) {

                const label =
                    select.closest(".form-group")
                          .querySelector("label")
                          .innerText;

                missingFields.push(label);

                if (!firstInvalidField) {
                    firstInvalidField = select;
                }
            }
        });

        // ================= SHOW ERROR =================

        if (missingFields.length > 0) {

            let message =
                "Please complete all required fields before submitting.\n\n";

            message += "Missing fields:\n\n";

            missingFields.forEach(field => {

                message += `• ${field}\n`;

            });

            alert(message);

            firstInvalidField.focus();

            return;
        }

        // ================= BUILD DATA =================

        const data = {

            job: form.job.value,
            age: form.age.value,
            previous: form.previous.value,
            campaign: form.campaign.value,
            duration: form.duration.value,
            pdays: form.pdays.value,

            contact: form.contact.value,
            poutcome: form.poutcome.value,

            marital: form.marital.value,
            education: form.education.value,
            default: form.default.value,

            housing: form.housing.value,
            loan: form.loan.value,

            month: form.month.value,
            day_of_week: form.day_of_week.value

        };

        try {

            const response = await fetch("/predict", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)

            });

            const result = await response.json();

            console.log(result);

            // ================= UPDATE RESULT =================

            updatePrediction(result);
            updateOpportunity(result);
            updateFactors(result);
            updateSummary(result);
            updateRecommendation(result);

        }
        catch (error) {

            console.error(error);

            alert(
                "Prediction failed. Please try again."
            );

        }

    });

});