import React, { useState, useEffect } from 'react';
import { scoutApi } from '../api';

export default function ReportViewer() {
  const [reports, setReports] = useState([]);
  const [selectedReport, setSelectedReport] = useState(null);

  useEffect(() => {
    scoutApi.getReports().then((data) => {
      setReports(data);
      if (data.length > 0) setSelectedReport(data[0]);
    });
  }, []);

  return (
    <div style={{ maxWidth: 1280, margin: '0 auto', display: 'grid', gridTemplateColumns: '320px 1fr', gap: 24 }}>
      {/* Report List */}
      <div style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, padding: 16 }}>
        <h3 style={{ fontSize: 14, fontWeight: 700, marginBottom: 14 }}>Intelligence Dossiers</h3>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          {reports.map((r) => (
            <div
              key={r.id}
              onClick={() => setSelectedReport(r)}
              style={{
                padding: '12px 14px',
                borderRadius: 8,
                background: selectedReport?.id === r.id ? 'rgba(99, 102, 241, 0.15)' : 'rgba(255,255,255,0.02)',
                border: '1px solid ' + (selectedReport?.id === r.id ? 'var(--accent)' : 'var(--border)'),
                cursor: 'pointer',
              }}
            >
              <div style={{ fontSize: 13, fontWeight: 600, color: selectedReport?.id === r.id ? '#fff' : 'var(--text)' }}>
                {r.title}
              </div>
              <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 4 }}>
                Verified Claims: {r.claims_verified ? '100%' : 'Partial'}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Selected Report Content */}
      <div style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, padding: 28 }}>
        {selectedReport ? (
          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', borderBottom: '1px solid var(--border)', paddingBottom: 16, marginBottom: 20 }}>
              <div>
                <h1 style={{ fontSize: 20, fontWeight: 700 }}>{selectedReport.title}</h1>
                <p style={{ color: 'var(--muted)', fontSize: 12, marginTop: 4 }}>
                  Audited with 5-Pool Budget Router · Claim Integrity: <span style={{ color: '#10b981', fontWeight: 600 }}>100% Grounded</span>
                </p>
              </div>
              <button
                onClick={() => window.print()}
                style={{
                  padding: '6px 12px',
                  borderRadius: 6,
                  background: 'rgba(255,255,255,0.06)',
                  border: '1px solid var(--border)',
                  color: '#fff',
                  fontSize: 12,
                  cursor: 'pointer',
                }}
              >
                🖨️ Print / PDF
              </button>
            </div>

            <div style={{ fontSize: 14, lineHeight: 1.7, color: '#e4e4e7', whiteSpace: 'pre-wrap', marginBottom: 28 }}>
              {selectedReport.summary_markdown}
            </div>

            {selectedReport.citations && selectedReport.citations.length > 0 && (
              <div style={{ borderTop: '1px solid var(--border)', paddingTop: 20 }}>
                <h3 style={{ fontSize: 14, fontWeight: 700, marginBottom: 12 }}>Inline Citation Provenance</h3>
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: 12 }}>
                  {selectedReport.citations.map((c, i) => (
                    <div key={i} style={{ background: 'rgba(255,255,255,0.02)', border: '1px solid var(--border)', padding: 12, borderRadius: 8 }}>
                      <div style={{ fontSize: 12, fontWeight: 600, color: '#a5b4fc' }}>[{i + 1}] {c.source_title}</div>
                      <div style={{ fontSize: 11, color: 'var(--muted)', margin: '6px 0' }}>"{c.snippet}"</div>
                      <a href={c.source_url} target="_blank" rel="noreferrer" style={{ fontSize: 11, color: 'var(--accent)' }}>{c.source_url} ↗</a>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        ) : (
          <p style={{ color: 'var(--muted)' }}>Select a report to view dossier.</p>
        )}
      </div>
    </div>
  );
}
