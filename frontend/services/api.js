const BASE = 'http://localhost:8000';

export async function api(path, options = {}) {
  const token = localStorage.getItem('token');
  const response = await fetch(`${BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...(options.headers || {}),
    },
    ...options,
  });
  if (!response.ok) {
    const err = await response.text();
    throw new Error(err || 'Error de API');
  }
  return response.json();
}

export async function login(username, password) {
  const data = new URLSearchParams();
  data.append('username', username);
  data.append('password', password);
  const response = await fetch(`${BASE}/api/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: data,
  });
  if (!response.ok) throw new Error('Credenciales inválidas');
  return response.json();
}
