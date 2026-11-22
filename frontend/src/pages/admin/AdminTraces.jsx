import React, { useState, useEffect } from 'react';
import { scoutApi } from '../../api';

export default function AdminTraces() {
  const [traces, setTraces] = useState([]);

  useEffect(() => {
    scoutApi.getTraces().then(setTraces);
  }, []);

  return (
    <div>
      <h1 style={{ fontSize: 22, fontWeight: 700, marginBottom: 6 }}>Audit Traces & Telemetry</h1>
      <p style={{ color: 'var(--muted)', fontSize: 13, marginBottom: 24 }}>
        Detailed node execution timings, token attribution, and cost telemetry per research run.
      </p>

      <div style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, overflow: 'hidden' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13 }}>
          <thead>
            <tr style={{ borderBottom: '1px solid var(--border)', color: 'var(--muted)', fontSize: 12 }}>
              <th style={{ padding: '12px 16px' }}>Trace ID</th>
              <th style={{ padding: '12px 16px' }}>Graph Node</th>
              <th style={{ padding: '12px 16px' }}>Model Used</th>
              <th style={{ padding: '12px 16px' }}>Tokens</th>
              <th style={{ padding: '12px 16px' }}>Cost</th>
              <th style={{ padding: '12px 16px' }}>Latency</th>
            </tr>
          </thead>
          <tbody>
            {traces.map((t) => (
              <tr key={t.id} style={{ borderBottom: '1px solid var(--border)' }}>
                <td style={{ padding: '12px 16px', fontFamily: 'monospace', fontSize: 11, color: 'var(--muted)' }}>{t.id}</td>
                <td style={{ padding: '12px 16px', fontWeight: 600 }}>{t.node_name}</td>
                <td style={{ padding: '12px 16px', color: 'var(--muted)' }}>{t.model_used}</td>
                <td style={{ padding: '12px 16px' }}>{t.tokens_used}</td>
                <td style={{ padding: '12px 16px', fontFamily: 'monospace' }}>${t.cost_usd.toFixed(4)}</td>
                <td style={{ padding: '12px 16px', color: '#a5b4fc' }}>{t.latency_ms}ms</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
