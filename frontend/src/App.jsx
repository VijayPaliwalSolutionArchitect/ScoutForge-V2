import React from 'react';
import { Routes, Route, Link, NavLink } from 'react-router-dom';
import ClientDashboard from './pages/ClientDashboard';
import ReportViewer from './pages/ReportViewer';
import WatchlistsPage from './pages/WatchlistsPage';
import AdminLayout from './pages/admin/AdminLayout';
import AdminDashboard from './pages/admin/AdminDashboard';
import AdminAgents from './pages/admin/AdminAgents';
import AdminTools from './pages/admin/AdminTools';
import AdminModels from './pages/admin/AdminModels';
import AdminTraces from './pages/admin/AdminTraces';

export default function App() {
  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <header style={{
        height: 60,
        borderBottom: '1px solid var(--border)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        padding: '0 24px',
        background: 'rgba(18, 18, 23, 0.8)',
        backdropFilter: 'blur(12px)',
        position: 'sticky',
        top: 0,
        zIndex: 50
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
          <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 700, fontSize: 16 }}>
            <span style={{ color: 'var(--accent)', fontSize: 20 }}>⚡</span>
            <span>Scout<span style={{ color: 'var(--accent)' }}>Forge</span> V2</span>
          </Link>
          <nav style={{ display: 'flex', gap: 16, fontSize: 13, fontWeight: 500 }}>
            <NavLink to="/" end style={({ isActive }) => ({ color: isActive ? '#fff' : 'var(--muted)' })}>Campaigns & Leads</NavLink>
            <NavLink to="/reports" style={({ isActive }) => ({ color: isActive ? '#fff' : 'var(--muted)' })}>Research Dossiers</NavLink>
            <NavLink to="/watchlists" style={({ isActive }) => ({ color: isActive ? '#fff' : 'var(--muted)' })}>Watchlists</NavLink>
          </nav>
        </div>
        <div>
          <Link to="/admin" style={{
            fontSize: 12,
            fontWeight: 600,
            padding: '6px 12px',
            borderRadius: 6,
            background: 'rgba(99, 102, 241, 0.15)',
            border: '1px solid rgba(99, 102, 241, 0.3)',
            color: '#a5b4fc'
          }}>
            ⚙️ SHIVAM Admin Console
          </Link>
        </div>
      </header>

      <main style={{ flex: 1, padding: 24 }}>
        <Routes>
          <Route path="/" element={<ClientDashboard />} />
          <Route path="/reports" element={<ReportViewer />} />
          <Route path="/watchlists" element={<WatchlistsPage />} />
          
          <Route path="/admin" element={<AdminLayout />}>
            <Route index element={<AdminDashboard />} />
            <Route path="agents" element={<AdminAgents />} />
            <Route path="tools" element={<AdminTools />} />
            <Route path="models" element={<AdminModels />} />
            <Route path="traces" element={<AdminTraces />} />
          </Route>
        </Routes>
      </main>
    </div>
  );
}
