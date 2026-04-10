import { useEffect, useState } from 'react';
import Table from '../components/Table';
import { api } from '../services/api';

export default function IngredientsPage() {
  const [items, setItems] = useState([]);
  const [form, setForm] = useState({ nombre: '', categoria: '', unidad: 'kg', stock_actual: 0, stock_minimo: 0, costo_unitario: 0 });

  const load = () => api('/api/ingredients/').then(setItems);
  useEffect(() => { load(); }, []);

  const save = async (e) => {
    e.preventDefault();
    await api('/api/ingredients/', { method: 'POST', body: JSON.stringify(form) });
    setForm({ nombre: '', categoria: '', unidad: 'kg', stock_actual: 0, stock_minimo: 0, costo_unitario: 0 });
    load();
  };

  return (
    <div>
      <h1>Ingredientes</h1>
      <form className="card form-grid" onSubmit={save}>
        <input placeholder="Nombre" value={form.nombre} onChange={(e) => setForm({ ...form, nombre: e.target.value })} required />
        <input placeholder="Categoría" value={form.categoria} onChange={(e) => setForm({ ...form, categoria: e.target.value })} required />
        <input placeholder="Unidad" value={form.unidad} onChange={(e) => setForm({ ...form, unidad: e.target.value })} required />
        <input placeholder="Stock" type="number" value={form.stock_actual} onChange={(e) => setForm({ ...form, stock_actual: Number(e.target.value) })} />
        <input placeholder="Stock mínimo" type="number" value={form.stock_minimo} onChange={(e) => setForm({ ...form, stock_minimo: Number(e.target.value) })} />
        <input placeholder="Costo" type="number" value={form.costo_unitario} onChange={(e) => setForm({ ...form, costo_unitario: Number(e.target.value) })} />
        <button type="submit">Guardar</button>
      </form>
      <Table
        columns={['ID', 'Nombre', 'Categoría', 'Stock', 'Mínimo', 'Costo', 'Unidad']}
        rows={items.map((it) => [it.id, it.nombre, it.categoria, it.stock_actual, it.stock_minimo, it.costo_unitario, it.unidad])}
      />
    </div>
  );
}
