(() => {
  "use strict";
  const status = document.getElementById("walletDemoStatus");
  const connect = document.getElementById("walletDemoConnect");
  const network = document.getElementById("walletDemoNetwork");
  const disconnect = document.getElementById("walletDemoDisconnect");
  let connected = false, sepolia = false;
  function render() {
    status.textContent = connected ? "Conta fictícia DEMO-001 · " + (sepolia ? "Sepolia simulada" : "Rede de demonstração") : "Desconectado";
    connect.disabled = connected;
    network.disabled = !connected || sepolia;
    disconnect.disabled = !connected;
  }
  connect.addEventListener("click", () => { connected = true; sepolia = false; render(); });
  network.addEventListener("click", () => { if (connected) { sepolia = true; render(); } });
  disconnect.addEventListener("click", () => { connected = false; sepolia = false; render(); });
  render();
})();
