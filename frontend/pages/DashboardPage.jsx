import { useEffect, useState } from 'react';
import StatCard from '../components/StatCard';
import { api } from '../services/api';

export default function DashboardPage() {
  const [data, setData] = useState(null);

  useEffect(() => {
    api('/api/reports/dashboard').then(setData).catch(console.error);
  }, []);

  if (!data) return <p>Cargando dashboard...</p>;

  return (
    <div>
      <h1>Dashboard</h1>
      <div className="grid-3">
        <StatCard label="Ingredientes" value={data.ingredientes_total} />
        <StatCard label="Compras del día" value={`$${data.compras_hoy}`} />
        <StatCard label="Consumo del día" value={data.consumo_hoy} />
        <StatCard label="Gastos del día" value={`$${data.gastos_hoy}`} />
        <StatCard label="Por agotarse" value={data.ingredientes_por_agotarse} />
        <StatCard label="Alertas" value={data.alertas.length} />
      </div>
      <div className="card">
        <h3>Alertas activas</h3>
        <ul>
          {data.alertas.map((a, i) => <li key={i}>{a.mensaje}</li>)}
        </ul>
      </div>
    </div>
  );
}
