import { useEffect, useState } from 'react';
import Table from '../components/Table';
import { api } from '../services/api';

export default function RecipesPage() {
  const [rows, setRows] = useState([]);
  useEffect(() => { api('/api/recipes/').then(setRows); }, []);
  return (
    <div>
      <h1>Recetas</h1>
      <Table
        columns={['ID', 'Receta', 'Precio venta', 'Costo', 'Utilidad aprox']}
        rows={rows.map((r) => [r.id, r.nombre, `$${r.precio_venta}`, `$${r.costo_calculado}`, `$${(r.precio_venta - r.costo_calculado).toFixed(2)}`])}
      />
    </div>
  );
}
