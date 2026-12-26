const KEY = "todoTasks";
let tasks = JSON.parse(localStorage.getItem(KEY) || "null") || [
  { title: "Learn Python", done: true },
  { title: "Build a rental dashboard", done: false },
  { title: "Apply for an internship", done: false },
];
let filter = "all";

const $ = (id) => document.getElementById(id);
const save = () => localStorage.setItem(KEY, JSON.stringify(tasks));

function render() {
  const done = tasks.filter((t) => t.done).length;
  $("subtitle").textContent = `${done} of ${tasks.length} tasks completed`;
  $("progressBar").style.width = tasks.length ? `${(done / tasks.length) * 100}%` : "0";

  const visible = tasks
    .map((task, index) => ({ ...task, index }))
    .filter((t) => filter === "all" || (filter === "done") === t.done);

  $("empty").hidden = visible.length > 0;
  $("taskList").innerHTML = visible
    .map(
      (t) => `<li class="task ${t.done ? "done" : ""}">
        <button class="check" data-toggle="${t.index}" aria-label="Toggle task">${t.done ? "✓" : ""}</button>
        <span>${t.title.replace(/</g, "&lt;")}</span>
        <button class="delete" data-delete="${t.index}" aria-label="Delete task">✕</button>
      </li>`
    )
    .join("");
}

$("addForm").addEventListener("submit", (e) => {
  e.preventDefault();
  const title = $("taskInput").value.trim();
  if (!title) return;
  tasks.push({ title, done: false });
  $("taskInput").value = "";
  save();
  render();
});

$("taskList").addEventListener("click", (e) => {
  const toggle = e.target.closest("[data-toggle]");
  const del = e.target.closest("[data-delete]");
  if (toggle) tasks[+toggle.dataset.toggle].done = !tasks[+toggle.dataset.toggle].done;
  if (del) tasks.splice(+del.dataset.delete, 1);
  if (toggle || del) { save(); render(); }
});

document.querySelectorAll(".chip").forEach((chip) =>
  chip.addEventListener("click", () => {
    document.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
    chip.classList.add("active");
    filter = chip.dataset.filter;
    render();
  })
);

$("clearDone").addEventListener("click", () => {
  tasks = tasks.filter((t) => !t.done);
  save();
  render();
});

render();
