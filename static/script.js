function predictScore() {
    let hours = document.getElementById("hours").value;
    let sleep = document.getElementById("sleep").value;

    // 1. Khali field check karna
    if (hours === "" || sleep === "") {
        alert("Pehle dono dabba bharo bhai!");
        return; // Function yahi ruk jayega
    }

    // 2. Number check karna (isNan = is Not a Number)
    if (isNaN(hours) || isNaN(sleep)) {
        alert("Sirf number allow hain!");
        return;
    }

    // Agar sab sahi hai, tab fetch chalao
    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ hours: hours, sleep: sleep })
    })
    .then(res => res.json())
    .then(data => {
        if (data.error) {
            alert(data.error); // Server wala error dikhana
        } else {
            document.getElementById("result").innerText = "Predicted Score: " + data.score;
        }
    });
}