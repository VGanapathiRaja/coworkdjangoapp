// alert('hii team')// // alert("hii team")

let myIcon = document.getElementById("myicons");
let myMenus = document.getElementById("mymenus");

myIcon.addEventListener("click", () => {
    myMenus.classList.toggle("open")
    // myMenus.classList.add("open")
    // myMenus.classList.remove("open")
    if (myMenus.classList.contains("open")) {

    }
    else {

    }
})



function hello(msg1, msg2) {
    console.log("hello wold", msg1, msg2)
}

hello("hii", 200)


const form = document.getElementById("signinForm");

const uname = document.getElementById("uname");
const ugmail = document.getElementById("ugmail");
const upassword = document.getElementById("upassword");

const togglePassword = document.getElementById("togglePassword");

// Show / Hide Password

togglePassword.addEventListener("click", function () {

    if (upassword.type === "password") {
        upassword.type = "text";
        togglePassword.textContent = "Hide";
    } else {
        upassword.type = "password";
        togglePassword.textContent = "Show";
    }

});

// Form Validation

form.addEventListener("submit", function (event) {

    event.preventDefault();

    let isValid = true;

    // Clear old errors

    document.querySelectorAll(".error").forEach(error => {
        error.textContent = "";
    });

    document.getElementById("successMessage").textContent = "";

    // Username Validation

    if (uname.value.trim().length < 3) {

        document.getElementById("nameError").textContent =
            "Username must contain at least 3 characters";

        isValid = false;
    }

    // Gmail Validation

    const emailPattern = /^[a-zA-Z0-9._%+-]+@gmail\.com$/;

    if (!emailPattern.test(ugmail.value.trim())) {

        document.getElementById("emailError").textContent =
            "Please enter a valid Gmail address";

        isValid = false;
    }

    // Password Validation

    if (upassword.value.length < 8) {

        document.getElementById("passwordError").textContent =
            "Password must contain at least 8 characters";

        isValid = false;
    }

    // Successful Submission

    if (isValid) {

        const formData = {
            username: uname.value.trim(),
            email: ugmail.value.trim(),
            password: upassword.value
        };
        console.log("Form Data:", formData);

        document.getElementById("successMessage").textContent =
            "Login successful! Redirecting...";

        form.querySelector(".submit-btn").disabled = true;

        setTimeout(function () {
            window.location.href = "index.html";
        }, 1500);

    }

});
