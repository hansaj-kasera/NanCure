function updateValues() {
    ageVal.innerText = age.value;
    weightVal.innerText = weight.value;
    heightVal.innerText = height.value;
}

document.querySelectorAll("input").forEach(el => {
    el.addEventListener("input", updateValues);
});

// 🔥 NEW SIMPLE FUNCTION
function calculate() {
    const params = new URLSearchParams({
        age: age.value,
        weight: weight.value,
        height: height.value,
        gender: gender.value,
        activity: activity.value,
        goal: goal.value,
        diet: document.getElementById("diet").value
    });

    // 👉 redirect to dashboard
    window.location.href = "/calculate?" + params.toString();
}