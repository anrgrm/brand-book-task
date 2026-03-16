import axios from 'axios';

const api = axios.create({ baseURL: 'http://localhost:8000/api' });

export const getProducts = () => api.get('/products/');
export const getCart = () => api.get('/cart/');
export const addToCart = (product_id) => api.post('/cart/add/', { product_id });
export const updateCart = (id, quantity) => api.patch(`/cart/${id}/update/`, { quantity });
export const removeFromCart = (id) => api.delete(`/cart/${id}/remove/`);
