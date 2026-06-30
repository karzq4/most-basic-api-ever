async function sendData() {

    const name = document.getElementById('username').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    if (!name || !email || !password){
        alert("fields are empty")
        return; 
    }
    
    const response = await fetch("http://127.0.0.1:8000/create-user",{
        method : "POST",
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            name: name,
            surname: "User",
            email: email,
            password: password
        })
    }
    );

    const result = await response.json();
    document.getElementById('responseMessage').innerText = "User created!"




}



async function sendDataSignIn() {
    const email = document.getElementById('email_s').value;
    const password = document.getElementById('password_s').value;
    if (!email || !password){
        alert("fields are empty")
        return; 
    }
    
    const response = await fetch("http://127.0.0.1:8000/log-in",{
        method : "POST",
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            email: email,
            password: password
        })
    }
    );

    const result = await response.json();
    if (response.ok) {
        document.getElementById('responseMessage').innerText = result;
        document.getElementById('responseMessage').innerText = "Welcome Back" 
        if (result.is_admin === true){
            document.getElementById("admin").style.display = 'block';

        }
} 
    else {
        document.getElementById('responseMessage').innerText = "Login failed!";
}
        
        
}


async function deletebyid() {
    const id = document.getElementById("deletebyid").value;
    if (!id){
        alert("fields are empty")
        return;
    }
    const responseDelete = await fetch(`http://127.0.0.1:8000/delete-by-id/${id}`,
        {
            method : "DELETE"
        }
    
    )

    const resultDelete = await responseDelete.json();
    if (!responseDelete.ok){
        document.getElementById('responseMessage').innerText = "delete failed";
    }
    else
        alert("user deleted")
    
}
