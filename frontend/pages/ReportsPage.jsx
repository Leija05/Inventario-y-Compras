import { useEffect, useState } from 'react';
import Table from '../components/Table';
import { api } from '../services/api';

export default function ReportsPage() {
  const [costs, setCosts] = useState(null);
  const [profit, setProfit] = useState([]);

  useEffect(() => {
    api('/api/reports/costs').then(setCosts);
    api('/api/reports/profitability').then(setProfit);
  }, []);

  return (
    <div>
      <h1>Reportes</h1>
      {costs && (
        <div className="grid-3">
          <div className="card">Costo diario: ${costs.costo_diario}</div>
          <div className="card">Costo mensual: ${costs.costo_mensual}</div>
          <div className="card">Inventario total: ${costs.costo_total_inventario}</div>
        </div>
      )}
      <div className="card row-gap">
        <a href="http://localhost:8000/api/reports/movements.xlsx" target="_blank">Exportar movimientos a Excel</a>
        <a href="http://localhost:8000/api/reports/dashboard.pdf" target="_blank">Exportar dashboard a PDF</a>
      </div>
      <Table
        columns={['Receta', 'Costo', 'Precio', 'Utilidad']}
        rows={profit.map((p) => [p.receta, `$${p.costo}`, `$${p.precio_venta}`, `$${p.utilidad}`])}
      />
    </div>
  );
}
