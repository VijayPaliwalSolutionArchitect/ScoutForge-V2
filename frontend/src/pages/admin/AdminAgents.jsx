import React, { useState, useEffect } from 'react';
import { scoutApi } from '../../api';

export default function AdminAgents() {
  const [agents, setAgents] = useState({});

  useEffect(() => {
    scoutApi.getAgents().then(setAgents);
  }, []);

  return (
    <div>
      <h1 style={{ fontSize: 22, fontWeight: 700, marginBottom: 6 }}>Agent Persona Configurations</h1>
      <p style={{ color: 'var(--muted)', fontSize: 13, marginBottom: 24 }}>
        Configure the 4-node research graph: Planner, Researcher, and Verifier system instructions.
      </p>

      <div style={{ display: 'grid', gap: 18 }}>
        {Object.entries(agents).map(([persona, config]) => (
          <div key={persona} style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, padding: 20 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
              <div style={{ fontWeight: 700, fontSize: 15, textTransform: 'capitalize' }}>{persona} Persona Node</div>
              <span style={{ fontSize: 11, background: 'rgba(99, 102, 241, 0.15)', color: '#a5b4fc', padding: '3px 8px', borderRadius: 4 }}>
                Pool: {config.model_pool}
              </span>
            </div>
            <textarea
              defaultValue={config.system_prompt}
              rows={3}
              style={{ width: '100%', padding: '10px 12px', background: 'rgba(255,255,255,0.03)', border: '1px solid var(--border)', borderRadius: 8, color: '#e4e4e7', fontSize: 13, fontFamily: 'inherit' }}
            />
            <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: 10 }}>
              <button style={{ padding: '6px 14px', background: 'var(--accent)', border: 'none', color: '#fff', borderRadius: 6, fontSize: 12, fontWeight: 600, cursor: 'pointer' }}>
                Save Instructions
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
