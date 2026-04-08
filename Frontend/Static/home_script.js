async function startcamera() {
    const res=await fetch("/start",{method:"post"});
    const data=await res.json();
    document.getElementById("output").innerHTML=data.status
}

async function closecamera() {
    const res=await fetch("/stop",{method:"post"});
    const data=await res.json();
    document.getElementById("output").innerHTML=data.status
}

async function logout() {
    await fetch("/logout", { method: "POST" });
    window.location.href = "/login";
}