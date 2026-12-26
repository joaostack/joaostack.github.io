const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const source = fs.readFileSync(path.join(__dirname, "..", "script.js"), "utf8");

function fixture({ clipboard, legacy = true }) {
  const code = { textContent: "bash install.sh --dry-run" };
  const status = { textContent: "" };
  let listener;
  let oldFocused = false;
  let fallback = "";
  const button = {
    dataset: { copy: "example" }, hidden: true, textContent: "Copiar",
    addEventListener(name, callback) { assert.equal(name, "click"); listener = callback; }
  };
  let field;
  const document = {
    getElementById(id) { return id === "copy-status" ? status : id === "example" ? code : null; },
    querySelectorAll() { return [button]; },
    activeElement: { focus() { oldFocused = true; } },
    createElement() {
      field = { style: {}, setAttribute() {}, select() {}, remove() {} };
      return field;
    },
    body: { appendChild() {} },
    execCommand(name) { assert.equal(name, "copy"); fallback = field.value; return legacy; }
  };
  const context = { document, navigator: { clipboard }, window: { setTimeout() {} } };
  vm.runInNewContext(source, context);
  return { button, status, trigger: () => listener(), fallback: () => fallback, focused: () => oldFocused };
}

test("copy button reveals and copies exact command", async () => {
  let text;
  const f = fixture({ clipboard: { async writeText(value) { text = value; } } });
  assert.equal(f.button.hidden, false);
  await f.trigger();
  assert.equal(text, "bash install.sh --dry-run");
  assert.equal(f.button.textContent, "Copiado!");
  assert.equal(f.status.textContent, "Comando copiado.");
});

test("clipboard fallback preserves content and focus", async () => {
  const f = fixture({ clipboard: { async writeText() { throw new Error("denied"); } } });
  await f.trigger();
  assert.equal(f.fallback(), "bash install.sh --dry-run");
  assert.equal(f.focused(), true);
  assert.equal(f.button.textContent, "Copiado!");
});

test("failed copy provides a readable alternative", async () => {
  const f = fixture({ legacy: false });
  await f.trigger();
  assert.equal(f.button.textContent, "Copie o texto");
  assert.match(f.status.textContent, /manualmente/);
});
