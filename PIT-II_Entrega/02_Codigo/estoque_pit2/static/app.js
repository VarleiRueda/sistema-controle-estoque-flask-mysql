// Comportamentos de interface (IHC): confirmação, fechar alertas e validação leve.
document.addEventListener("DOMContentLoaded", () => {
  // Confirmação antes de ações destrutivas (formulários com data-confirmar)
  document.querySelectorAll("form[data-confirmar]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      if (!window.confirm(form.dataset.confirmar)) e.preventDefault();
    });
  });

  // Fechar alertas manualmente
  document.querySelectorAll(".alerta .fechar").forEach((btn) => {
    btn.addEventListener("click", () => btn.closest(".alerta").remove());
  });

  // Alertas de sucesso somem sozinhos após alguns segundos
  document.querySelectorAll(".alerta-sucesso").forEach((el) => {
    setTimeout(() => el.remove(), 5000);
  });

  // Feedback imediato: marca campos obrigatórios vazios ao enviar
  document.querySelectorAll("form.formulario").forEach((form) => {
    form.addEventListener("submit", (e) => {
      let invalido = false;
      form.querySelectorAll("[required]").forEach((campo) => {
        const vazio = !campo.value.trim();
        campo.classList.toggle("invalido", vazio);
        if (vazio) invalido = true;
      });
      if (invalido) {
        e.preventDefault();
        const primeiro = form.querySelector(".invalido");
        if (primeiro) primeiro.focus();
      }
    });
  });
});
