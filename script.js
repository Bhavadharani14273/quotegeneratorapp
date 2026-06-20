const API = "http://127.0.0.1:5000";

async function getQuote(){

try{

let response = await fetch(API+"/quote");

let data = await response.json();

document.getElementById("quote").innerHTML=data.quote;

document.getElementById("author").innerHTML="- "+data.author;

loadHistory();

}

catch(error){

alert("Backend Not Running");

}

}

async function loadHistory(){

let response = await fetch(API+"/history");

let data = await response.json();

let history=document.getElementById("history");

history.innerHTML="";

data.forEach(item=>{

history.innerHTML+=`

<li>

<b>${item.quote}</b>

<br>

${item.author}

</li>

`;

});

}

window.onload=loadHistory;