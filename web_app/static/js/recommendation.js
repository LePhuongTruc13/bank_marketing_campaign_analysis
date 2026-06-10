function updateRecommendation(result) {

    const recommendationText =
        document.getElementById(
            "recommendationText"
        );

    const recommendationList =
        document.getElementById(
            "recommendationList"
        );

    recommendationText.textContent =
        result.recommendation_text;

    recommendationList.innerHTML = "";

    result.recommendation.forEach(item => {

        recommendationList.innerHTML += `
            <li>• ${item}</li>
        `;

    });

}