const API_URL = "http://127.0.0.1:8000";

async function signup() {

    const name =
        document.getElementById("name").value;

    const email =
        document.getElementById("email").value;

    const password =
        document.getElementById("password").value;

    const response = await fetch(
        `${API_URL}/signup`,
        {
            method: "POST",
            headers: {
                "Content-Type":
                "application/json"
            },
            body: JSON.stringify({
                name,
                email,
                password
            })
        }
    );

    const data =
        await response.json();

    alert(data.message);

    if (
        data.message ===
        "Signup successful"
    ) {
        window.location.href =
            "login.html";
    }
}

async function login() {

    const email =
        document.getElementById("email").value;

    const password =
        document.getElementById("password").value;

    const response = await fetch(
        `${API_URL}/login`,
        {
            method: "POST",
            headers: {
                "Content-Type":
                "application/json"
            },
            body: JSON.stringify({
                email,
                password
            })
        }
    );

    const data =
        await response.json();

    alert(data.message);

    if (
        data.message ===
        "Login Successful"
    ) {

        sessionStorage.setItem(
            "userEmail",
            data.email
        );

        sessionStorage.setItem(
            "userName",
            data.name
        );

        window.location.href =
            "dashboard.html";
    }
}