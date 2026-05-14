function addMessage(text, sender){

    let chatBox = document.getElementById("chat-box")

    let div = document.createElement("div")

    if(sender == "user"){

        div.classList.add("user-msg")
    }

    else{

        div.classList.add("bot-msg")
    }

    div.innerText = text

    chatBox.appendChild(div)

    chatBox.scrollTop = chatBox.scrollHeight
}


/* Open Modal */

function openModal(){

    document.getElementById("loginModal").style.display = "flex"
}


/* Login */

function login(){

    let roll = document.getElementById("roll").value

    fetch('/login',{

        method:'POST',

        headers:{
            'Content-Type':'application/json'
        },

        body:JSON.stringify({
            roll_no:roll
        })

    })

    .then(res => res.json())

    .then(data => {

        if(data.status == "success"){

            addMessage(
                "Login Successful ✅ Welcome " + data.name,
                "bot"
            )

            document.getElementById("student-info").innerHTML =
                "✅ Logged in as " + data.name

            document.getElementById("loginModal").style.display = "none"
        }

        else{

            addMessage(
                "Invalid Roll Number ❌",
                "bot"
            )
        }

    })

}


/* Send Message */

function sendMsg(){

    let msg = document.getElementById("msg").value

    if(msg.trim() == ""){

        return
    }

    addMessage(msg, "user")

    document.getElementById("msg").value = ""

    fetch('/get',{

        method:'POST',

        headers:{
            'Content-Type':'application/json'
        },

        body:JSON.stringify({
            message:msg
        })

    })

    .then(res => res.json())

    .then(data => {

        addMessage(data.reply, "bot")

    })

}


/* Quick Buttons */

function quickMsg(text){

    document.getElementById("msg").value = text

    sendMsg()
}