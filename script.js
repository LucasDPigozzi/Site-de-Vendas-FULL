
const API = "http://127.0.0.1:8000"

async function register(){
  await fetch(API+"/register", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify({
      email:document.getElementById("email").value,
      password:document.getElementById("password").value
    })
  })
}

async function loadProducts(){
  const res = await fetch(API+"/products")
  const data = await res.json()
  const div = document.getElementById("products")
  data.forEach(p=>{
    div.innerHTML += `<p>${p.name} - ${p.price}</p>`
  })
}

loadProducts()
