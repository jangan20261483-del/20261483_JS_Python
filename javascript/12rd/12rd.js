const btn = document.getElementById("btn");
const demo = document.getElementById("demo");

btn.addEventListener("mouseover", function () {
    demo.textContent = "마우스 오버 되었습니다.";
});

btn.addEventListener("mouseout", function () {
    demo.textContent = "마우스 아웃 되었습니다.";
});

btn.addEventListener("click", function () {
    demo.textContent = "한번 눌렀습니다";
});

btn.addEventListener("dblclick", function () {
    demo.textContent = "더블 클릭 되었습니다";
});