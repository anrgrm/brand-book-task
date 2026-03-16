import { useEffect, useState } from 'react';
import { getProducts } from '../api';

export default function Home({ onAdd }) {
  const [products, setProducts] = useState([]);

  useEffect(() => { getProducts().then(r => setProducts(r.data)); }, []);

  return (
    <div className="grid">
      {products.map(p => (
        <div key={p.id} className="card">
          <img src={p.image || 'https://placehold.co/300x180?text=Product'} alt={p.name} />
          <h3>{p.name}</h3>
          <p>{p.description}</p>
          <div className="row">
            <span>₹{p.price}</span>
            <button onClick={() => onAdd(p.id)}>Add to Cart</button>
          </div>
        </div>
      ))}
    </div>
  );
}
