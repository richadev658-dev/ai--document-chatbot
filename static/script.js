const menuBtn = document.getElementById("menu-btn");
const sidebar = document.getElementById("sidebar");

menuBtn.onclick = function () {
    sidebar.classList.toggle("hide");
};

const pdf = document.getElementById("pdf");
const fileName = document.getElementById("file-name");

if(pdf){
    pdf.onchange = function(){

        if(pdf.files.length>0){

            fileName.innerHTML="📄 "+pdf.files[0].name;

        }

    };
}

function copyText(btn){

    let text = btn.parentElement.parentElement.innerText;

    text = text.replace("📋 Copy","");

    navigator.clipboard.writeText(text);

    btn.innerHTML="✅ Copied";

    setTimeout(function(){

        btn.innerHTML="📋 Copy";

    },2000);

}

function downloadChat(){

    let chat=document.querySelector(".chat-area").innerText;

    let blob=new Blob([chat],{type:"text/plain"});

    let a=document.createElement("a");

    a.href=URL.createObjectURL(blob);

    a.download="chat_history.txt";

    a.click();

}

const form=document.querySelector("form");

form.addEventListener("submit",function(){

    const thinking=document.getElementById("thinking");

    thinking.innerHTML="🤖 AI is thinking...";

});

window.onload=function(){

    let chat=document.querySelector(".chat-area");

    chat.scrollTop=chat.scrollHeight;

};