import { useMemo, useState } from 'react';
import DashboardPage from './pages/DashboardPage';
import IngredientsPage from './pages/IngredientsPage';
import PurchasesPage from './pages/PurchasesPage';
import RecipesPage from './pages/RecipesPage';
import ReportsPage from './pages/ReportsPage';
import LoginPage from './pages/LoginPage';

const menu = [
  { key: 'dashboard', label: 'Dashboard' },
  { key: 'ingredients', label: 'Ingredientes' },
  { key: 'purchases', label: 'Compras' },
  { key: 'recipes', label: 'Recetas' },
  { key: 'reports', label: 'Reportes' },
];

export default function App() {
  const [token, setToken] = useState(localStorage.getItem('token') || '');
  const [view, setView] = useState('dashboard');

  const page = useMemo(() => {
    const props = { token };
    if (view === 'ingredients') return <IngredientsPage {...props} />;
    if (view === 'purchases') return <PurchasesPage {...props} />;
    if (view === 'recipes') return <RecipesPage {...props} />;
    if (view === 'reports') return <ReportsPage {...props} />;
    return <DashboardPage {...props} />;
  }, [view, token]);

  if (!token) {
    return <LoginPage onLogin={(tk) => { localStorage.setItem('token', tk); setToken(tk); }} />;
  }

  return (
    <div className="layout">
      <aside className="sidebar">
        <h2>Inventario Restaurante</h2>
        {menu.map((item) => (
          <button key={item.key} className={view === item.key ? 'active' : ''} onClick={() => setView(item.key)}>
            {item.label}
          </button>
        ))}
        <button
          onClick={() => {
            localStorage.removeItem('token');
            setToken('');
          }}
        >
          Cerrar sesión
        </button>
      </aside>
      <main className="content">{page}</main>
    </div>
  );
}
