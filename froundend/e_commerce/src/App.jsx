import { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import './App.css';
import Home from './components/Home';
import Cart from './components/Cart';
import { addToCart } from './api';

export default function App() {
  const [cartCount, setCartCount] = useState(0);

  return (
    <Router>
      <nav>
        <Link to="/">Shop</Link>
        <Link to="/cart">Cart  {cartCount > 0 && <b>({cartCount})</b>}</Link>
      </nav>
      <main>
        <Routes>
          <Route path="/" element={<Home onAdd={async (id) => { await addToCart(id); setCartCount(c => c + 1); }} />} />
          <Route path="/cart" element={<Cart onCartChange={setCartCount} />} />
        </Routes>
      </main>
    </Router>
  );
}
