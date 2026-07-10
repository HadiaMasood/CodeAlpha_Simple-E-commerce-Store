document.addEventListener("DOMContentLoaded", function () {
    var messages = document.querySelectorAll(".messages .message");
    messages.forEach(function (msg, i) {
        setTimeout(function () {
            msg.style.transition = "opacity .4s ease";
            msg.style.opacity = "0";
            setTimeout(function () { msg.remove(); }, 400);
        }, 4000 + i * 300);
    });
});
