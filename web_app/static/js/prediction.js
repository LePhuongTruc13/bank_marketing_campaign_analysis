function updatePrediction(result) {

    document.getElementById(
        "predictionResult"
    ).textContent = result.prediction;

    document.getElementById(
        "probabilityScore"
    ).textContent =
        `Probability Score: ${result.probability}%`;

    document.getElementById(
        "predictionText"
    ).textContent =
        result.prediction_text;
}