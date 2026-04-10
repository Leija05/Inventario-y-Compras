import { useEffect, useState } from 'react';
import Table from '../components/Table';
import { api } from '../services/api';

export default function PurchasesPage() {
  const [rows, setRows] = useState([]);
  useEffect(() => { api('/api/purchases/').then(setRows); }, []);
  return (
    <div>
      <h1>Compras</h1>
      <p className="card">Registra compras desde API / Swagger para lotes múltiples y actualización de stock automática.</p>
      <Table columns={['ID', 'Fecha', 'Proveedor', 'Total']} rows={rows.map((r) => [r.id, r.fecha, r.proveedor_id, `$${r.total}`])} />
    </div>
  );
}
