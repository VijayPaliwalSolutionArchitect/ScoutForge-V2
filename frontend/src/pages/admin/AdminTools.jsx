import React, { useState, useEffect } from 'react';
import { scoutApi } from '../../api';

export default function AdminTools() {
  const [tools, setTools] = useState({});

  useEffect(() => {
    scoutApi.getTools().then(setTools);
  }, []);

  const handleToggle = (name, current) => {
    scoutApi.toggleTool(name, !current).then(() => {
      scoutApi.getTools().then(setTools);
    });
  };

  return (
    <div>
      <h1 style={{ fontSize: 22, fontWeight: 700, marginBottom: 6 }}>Tool Integration Toggles</h1>
      <p style={{ color: 'var(--muted)', fontSize: 13, marginBottom: 24 }}>
        Enable or disable research tools in real-time. Disabling blackholes tool calls from the research graph.
      </p>

      <div style={{ display: 'grid', gap: 14 }}>
        {Object.entries(tools).map(([name, data]) => (
          <div key={name} style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 10, padding: 18, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <div style={{ fontWeight: 600, fontSize: 15 }}>{name.replace('_', ' ').toUpperCase()}</div>
              <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 4 }}>
                Status: {data.enabled ? <span style={{ color: '#10b981' }}>Enabled</span> : <span style={{ color: '#ef4444' }}>Disabled</span>}
              </div>
            </div>
            <button
              onClick={() => handleToggle(name, data.enabled)}
              style={{
                padding: '6px 14px',
                borderRadius: 6,
                background: data.enabled ? 'rgba(239, 68, 68, 0.15)' : 'rgba(16, 185, 129, 0.15)',
                border: '1px solid ' + (data.enabled ? '#ef4444' : '#10b981'),
                color: data.enabled ? '#f87171' : '#34d399',
                fontSize: 12,
                fontWeight: 600,
                cursor: 'pointer',
              }}
            >
              {data.enabled ? 'Disable Tool' : 'Enable Tool'}
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
