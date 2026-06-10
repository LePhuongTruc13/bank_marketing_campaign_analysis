function updateFactors(result) {

    const factorsContainer =
        document.querySelector(".factors-list");

    factorsContainer.innerHTML = "";

    result.factors.forEach(factor => {

        factorsContainer.innerHTML += `
            <p>✓ <strong>${factor}</strong></p>
        `;

    });

}