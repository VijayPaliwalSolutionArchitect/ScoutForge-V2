import React from 'react';
import { NavLink, Outlet, Link } from 'react-router-dom';

class AdminErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null };
  }
  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }
  componentDidCatch(error, errorInfo) {
    console.error('[Admin Screen Error]', error, errorInfo);
  }
  render() {
    if (this.state.hasError) {
      return (
        <div style={{ padding: 40, color: 'var(--text)' }}>
          <div style={{ background: 'var(--card)', border: '1px solid #ef4444', borderRadius: 12, padding: 24, maxWidth: 500, margin: '40px auto' }}>
            <h3 style={{ color: '#ef4444', marginBottom: 8 }}>Admin Screen Error</h3>
            <p style={{ fontSize: 13, color: 'var(--muted)', marginBottom: 16 }}>{this.state.error?.message || 'Rendering error'}</p>
            <button onClick={() => window.location.reload()} style={{ padding: '6px 12px', background: 'var(--accent)', border: 'none', color: '#fff', borderRadius: 6, cursor: 'pointer' }}>
              🔄 Reload View
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

const ADMIN_NAV = [
  { to: '/admin', label: 'Overview', icon: '📊', end: true },
  { to: '/admin/agents', label: 'Agent Personas', icon: '🤖' },
  { to: '/admin/tools', label: 'Tool Toggles', icon: '🛠️' },
  { to: '/admin/models', label: '5-Pool AI Router', icon: '⚡' },
  { to: '/admin/traces', label: 'Audit Traces', icon: '🔍' },
];

export default function AdminLayout() {
  return (
    <AdminErrorBoundary>
      <div style={{ maxWidth: 1280, margin: '0 auto', display: 'grid', gridTemplateColumns: '220px 1fr', gap: 24 }}>
        <aside style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, padding: 16, height: 'fit-content' }}>
          <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 12, letterSpacing: 0.5 }}>
            SHIVAM Admin Console
          </div>
          <nav style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
            {ADMIN_NAV.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                style={({ isActive }) => ({
                  display: 'flex',
                  alignItems: 'center',
                  gap: 10,
                  padding: '8px 12px',
                  borderRadius: 6,
                  fontSize: 13,
                  fontWeight: isActive ? 600 : 500,
                  color: isActive ? '#fff' : 'var(--muted)',
                  background: isActive ? 'rgba(99, 102, 241, 0.15)' : 'transparent',
                })}
              >
                <span>{item.icon}</span>
                <span>{item.label}</span>
              </NavLink>
            ))}
          </nav>
          <div style={{ marginTop: 24, paddingTop: 16, borderTop: '1px solid var(--border)' }}>
            <Link to="/" style={{ fontSize: 12, color: 'var(--accent)' }}>← Back to Client Portal</Link>
          </div>
        </aside>

        <div>
          <Outlet />
        </div>
      </div>
    </AdminErrorBoundary>
  );
}
