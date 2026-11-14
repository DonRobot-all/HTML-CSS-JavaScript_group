<h1>Рекорды</h1>
<input id="name" placeholder="Имя">
<input id="crystals" type="number">
<button id="send">Отправить</button>
<ol id="list"></ol>
<script>
const list = document.getElementById("list");
async function load() {
  const r = await fetch("/api/scores");
  const scores = await r.json();
  list.innerHTML = "";
  scores.forEach(s => {
    const li = document.createElement("li");
    li.textContent = s.name + ": " + s.crystals;
    list.append(li);
  });
}

const nameIn = document.getElementById("name");
const sumIn = document.getElementById("crystals");
const sendBtn = document.getElementById("send");

sendBtn.addEventListener("click", async () => {
  await fetch("/api/scores", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      name: nameIn.value,
      crystals: Number(sumIn.value)
    })
  });
  load();
});
load();
</script>
