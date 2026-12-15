"use strict";

const login = document.querySelector("#login");
const calculator = document.querySelector("#calculator");
const credentials = document.querySelector("#credentials");
const calculation = document.querySelector("#calculation");
const account = document.querySelector("#account");
const logout = document.querySelector("#logout");
const result = document.querySelector("output");
const statusLine = document.querySelector('[role="status"]');
const alertLine = document.querySelector('[role="alert"]');
const { operation, a, b } = calculation.elements;

function updateOperation() {
  b.disabled = operation.value === "sqrt";
  b.parentElement.hidden = b.disabled;
  result.value = "—";
}

function showSession(username) {
  credentials.reset();
  calculation.reset();
  updateOperation();
  account.textContent = username;
  login.hidden = Boolean(username);
  calculator.hidden = !username;
  (username ? operation : credentials.elements.username).focus();
}

async function request(path, body, onSuccess) {
  const buttons = document.querySelectorAll("button");
  buttons.forEach(button => button.disabled = true);
  alertLine.textContent = "";
  try {
    const response = await fetch("/api/" + path, {
      cache: "no-store",
      method: body ? "POST" : "GET",
      headers: body ? { "Content-Type": "application/json" } : {},
      body: JSON.stringify(body),
    });
    const data = await response.json();
    if (response.ok) {
      onSuccess(data);
    } else if (response.status === 401 && path !== "login") {
      showSession(null);
      alertLine.textContent = "La sesión terminó. Volvé a ingresar.";
    } else {
      alertLine.textContent = response.status === 401
        ? "Usuario o contraseña incorrectos."
        : data.error || "No se pudo completar la solicitud.";
    }
  } catch {
    alertLine.textContent = "No se pudo contactar al servidor. Volvé a intentar.";
  } finally {
    buttons.forEach(button => button.disabled = false);
  }
}

credentials.addEventListener("submit", event => {
  event.preventDefault();
  request("login", Object.fromEntries(new FormData(credentials)), data => showSession(data.username));
});

logout.addEventListener("click", () => request("logout", {}, () => showSession(null)));

calculation.addEventListener("input", () => {
  updateOperation();
  alertLine.textContent = "";
});

calculation.addEventListener("submit", async event => {
  event.preventDefault();
  const body = { operation: operation.value, a: a.valueAsNumber };
  if (!b.disabled) body.b = b.valueAsNumber;
  result.value = "—";
  operation.disabled = a.disabled = b.disabled = true;
  await request("calculate", body, data => {
    result.value = String(data.result);
  });
  operation.disabled = a.disabled = false;
  b.disabled = operation.value === "sqrt";
});

request("session", undefined, data => showSession(data.username)).then(() => {
  statusLine.textContent = "";
  if (calculator.hidden && login.hidden) showSession(null);
});
