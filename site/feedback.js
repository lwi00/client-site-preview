// Feedback bar shown on every page of the preview. Relative URLs only, so the
// site works behind a path prefix as well as at the root of a domain.
const page = document.body.dataset.page;
const bar = document.createElement("div");
bar.className = "fb";
bar.innerHTML = `<form><input name="author" placeholder="Your name" required maxlength="80">
<textarea name="body" placeholder="A comment on this page?" required maxlength="2000"></textarea>
<button>Send</button><span class="ok" hidden>Sent, thank you.</span></form>`;
document.body.append(bar);
const form = bar.querySelector("form");
form.author.value = localStorage.getItem("author") || "";
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  localStorage.setItem("author", form.author.value);
  const res = await fetch("api/comments", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ page, author: form.author.value, body: form.body.value }),
  });
  if (res.ok) { form.body.value = ""; bar.querySelector(".ok").hidden = false; }
});
