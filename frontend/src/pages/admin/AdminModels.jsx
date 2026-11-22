import React, { useState, useEffect } from 'react';
import { scoutApi } from '../../api';

export default function AdminModels() {
  const [models, setModels] = useState(null);

  useEffect(() => {
    scoutApi.getModelRegistry().then(setModels);
  }, []);

  return (
    <div>
      <h1 style={{ fontSize: 22, fontWeight: 700, marginBottom: 6 }}>5-Pool AI Model Registry & Budgets</h1>
      <p style={{ color: 'var(--muted)', fontSize: 13, marginBottom: 24 }}>
        Dynamic model routing with monthly spend caps and automated hard-cap local fallback.
      </p>

      <div style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, overflow: 'hidden' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13 }}>
          <thead>
            <tr style={{ borderBottom: '1px solid var(--border)', color: 'var(--muted)', fontSize: 12 }}>
              <th style={{ padding: '12px 16px' }}>Model</th>
              <th style={{ padding: '12px 16px' }}>Request Pool</th>
              <th style={{ padding: '12px 16px' }}>Monthly Budget</th>
              <th style={{ padding: '12px 16px' }}>Spend Ledger</th>
              <th style={{ padding: '12px 16px' }}>Status</th>
            </tr>
          </thead>
          <tbody>
            {models?.models && Object.entries(models.models).map(([id, m]) => (
              <tr key={id} style={{ borderBottom: '1px solid var(--border)' }}>
                <td style={{ padding: '14px 16px', fontWeight: 600 }}>{m.display_name}</td>
                <td style={{ padding: '14px 16px' }}>
                  <span style={{ background: 'rgba(255,255,255,0.06)', padding: '2px 8px', borderRadius: 4, fontSize: 11 }}>
                    {m.pool}
                  </span>
                </td>
                <td style={{ padding: '14px 16px' }}>{m.monthly_budget_usd > 0 ? `$${m.monthly_budget_usd}.00` : 'Unmetered (Local)'}</td>
                <td style={{ padding: '14px 16px', fontFamily: 'monospace' }}>
                  ${(models.ledger?.spend_usd?.[id] || 0.0).toFixed(4)}
                </td>
                <td style={{ padding: '14px 16px', color: '#10b981', fontWeight: 600 }}>● Active</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
