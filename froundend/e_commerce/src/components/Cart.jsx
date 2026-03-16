import { useEffect, useState } from 'react';
import { getCart, updateCart, removeFromCart } from '../api';

export default function Cart({ onCartChange }) {
  const [items, setItems] = useState([]);

  const load = () => getCart().then(r => {
    setItems(r.data);
    onCartChange(r.data.reduce((s, i) => s + i.quantity, 0));
  });

  useEffect(() => { load(); }, []);

  const update = async (id, qty) => { await updateCart(id, qty); load(); };
  const remove = async (id) => { await removeFromCart(id); load(); };

  const total = items.reduce((s, i) => s + i.quantity * parseFloat(i.product_detail.price), 0);

  return (
    <div className="cart">
      <h2>Cart</h2>
      {items.length === 0 && <p>Cart is empty. <a href="/">Shop now</a></p>}
      {items.map(i => (
        <div key={i.id} className="cart-row">
          <img src={i.product_detail.image} alt={i.product_detail.name} />
          <span className="name">{i.product_detail.name}</span>
          <span>₹{i.product_detail.price}</span>
          <button onClick={() => update(i.id, i.quantity - 1)} disabled={i.quantity === 1}>−</button>
          <span>{i.quantity}</span>
          <button onClick={() => update(i.id, i.quantity + 1)}>+</button>
          <span>₹{(i.quantity * parseFloat(i.product_detail.price)).toFixed(2)}</span>
          <button onClick={() => remove(i.id)}>Remove</button>
        </div>
      ))}
      {items.length > 0 && <h3>Total: ₹{total.toFixed(2)}</h3>}
    </div>
  );
}
