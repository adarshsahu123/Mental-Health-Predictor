const form = document.getElementById("predictForm");
const resultBox = document.getElementById("result");

form.addEventListener("submit", async function(e){

    e.preventDefault();

    resultBox.innerHTML = "⏳ Analyzing Mental Health...";

    const data = {

        "Choose your gender":
            document.querySelector('input[name="gender"]:checked').value,

        "Age":
            Number(document.getElementById("age").value),

        "What is your course?":
            document.getElementById("course").value,

        "Your current year of Study":
            document.getElementById("year").value,

        "What is your CGPA?":
            document.getElementById("cgpa").value,

        "Marital status":
            document.querySelector('input[name="marital"]:checked').value,

        "Do you have Anxiety?":
            document.querySelector('input[name="anxiety"]:checked').value,

        "Do you have Panic attack?":
            document.querySelector('input[name="panic"]:checked').value,

        "Did you seek any specialist for a treatment?":
            document.querySelector('input[name="treatment"]:checked').value
    };

    console.log(data);

    try{

        const response = await fetch(
            "http://127.0.0.1:5000/predict",
            {
                method:"POST",

                headers:{
                    "Content-Type":"application/json"
                },

                body:JSON.stringify(data)
            }
        );

        const result = await response.json();

        console.log(result);

        if(result.prediction === "Yes"){

            resultBox.innerHTML = `
                <div style="color:#ff4d6d;font-size:28px;font-weight:bold;">
                    🔴 High Depression Risk
                </div>

                <p style="margin-top:10px;color:#e2e8f0;">
                    Your stress indicators appear high.
                    Try proper rest and healthy routines.
                </p>
            `;

        }
        else{

            resultBox.innerHTML = `
                <div style="color:#22c55e;font-size:28px;font-weight:bold;">
                    🟢 Low Depression Risk
                </div>

                <p style="margin-top:10px;color:#e2e8f0;">
                    Your current mental health indicators look stable.
                </p>
            `;
        }

    }
    catch(error){

        console.log(error);

        resultBox.innerHTML = `
            <div style="color:red;font-size:24px;">
                ❌ Backend Error
            </div>
        `;
    }

});