const age = document.getElementById("age");
const ageInput = document.getElementById("ageInput");

const weight = document.getElementById("weight");
const weightInput = document.getElementById("weightInput");
const weightUnit = document.getElementById("weightUnit");

const height = document.getElementById("height");
const heightInput = document.getElementById("heightInput");
const heightUnit = document.getElementById("heightUnit");


// ---------------- AGE SYNC ----------------

age.addEventListener("input", () => {
    ageInput.value = age.value;
});

ageInput.addEventListener("input", () => {
    age.value = ageInput.value;
});


// ---------------- WEIGHT SYNC ----------------

weight.addEventListener("input", () => {
    weightInput.value = weight.value;
});

weightInput.addEventListener("input", () => {
    weight.value = weightInput.value;
});


// ---------------- HEIGHT SYNC ----------------

const cmHeightGroup = document.getElementById("cmHeightGroup");
const ftHeightGroup = document.getElementById("ftHeightGroup");

const feetInput = document.getElementById("feetInput");
const inchInput = document.getElementById("inchInput");


// HEIGHT UNIT SWITCH

heightUnit.addEventListener("change", () => {

    if (heightUnit.value === "cm") {
        cmHeightGroup.style.display = "flex";
        ftHeightGroup.style.display = "none";
    }

    else {
        cmHeightGroup.style.display = "none";
        ftHeightGroup.style.display = "flex";
    }
});


// CM HEIGHT SYNC

height.addEventListener("input", () => {
    heightInput.value = height.value;
});

heightInput.addEventListener("input", () => {
    height.value = heightInput.value;
});


// ---------------- CALCULATE ----------------

function calculate() {

    let finalWeight = parseFloat(weightInput.value);
    let finalHeight = parseFloat(heightInput.value);

    // lbs → kg
    if (weightUnit.value === "lbs") {
        finalWeight = finalWeight * 0.453592;
    }

    // ft → cm
    if (heightUnit.value === "ft") {

    const feet = parseFloat(feetInput.value) || 0;
    const inches = parseFloat(inchInput.value) || 0;

    finalHeight = (feet * 30.48) + (inches * 2.54);
}

    const params = new URLSearchParams({
        age: ageInput.value,
        weight: finalWeight,
        height: finalHeight,
        gender: gender.value,
        activity: activity.value,
        goal: goal.value,
        diet: document.getElementById("diet").value
    });

    window.location.href = "/calculate?" + params.toString();
}