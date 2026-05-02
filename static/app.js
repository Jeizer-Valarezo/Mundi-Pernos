const carrito = new Map();

function money(value) {
  return `$${value.toFixed(2)}`;
}

function renderCarrito() {
  const list = document.getElementById("carrito");
  const totalNode = document.getElementById("total");
  list.innerHTML = "";

  let total = 0;
  for (const item of carrito.values()) {
    const subtotal = item.cantidad * item.precio;
    total += subtotal;
    const li = document.createElement("li");
    li.innerHTML = `<span>${item.nombre} x${item.cantidad}</span><span>${money(subtotal)}</span>`;
    list.appendChild(li);
  }

  totalNode.textContent = money(total);
}

function addToCart(producto) {
  const current = carrito.get(producto.id);
  if (current) {
    current.cantidad += 1;
  } else {
    carrito.set(producto.id, {
      id: producto.id,
      nombre: producto.nombre,
      precio: Number(producto.precio),
      cantidad: 1,
    });
  }
  renderCarrito();
}

function renderProductos(productos) {
  const container = document.getElementById("productos");
  for (const p of productos) {
    const btn = document.createElement("button");
    btn.className = "producto";
    btn.innerHTML = `
      <strong>${p.nombre}</strong><br>
      <small>Código: ${p.codigo}</small><br>
      <small>Stock: ${p.stock}</small><br>
      <strong>${money(Number(p.precio))}</strong>
    `;
    btn.addEventListener("click", () => addToCart(p));
    container.appendChild(btn);
  }
}

async function bootstrap() {
  const res = await fetch("/api/productos");
  const productos = await res.json();
  renderProductos(productos);
}

bootstrap();
