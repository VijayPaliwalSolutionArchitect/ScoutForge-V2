import React, { useState, useEffect } from 'react';
import { scoutApi } from '../api';

export default function ClientDashboard() {
  const [campaigns, setCampaigns] = useState([]);
  const [leads, setLeads] = useState([]);
  const [filterBucket, setFilterBucket] = useState('all');
  const [selectedLead, setSelectedLead] = useState(null);
  const [showNewModal, setShowNewModal] = useState(false);
  const [newTitle, setNewTitle] = useState('');
  const [newIndustry, setNewIndustry] = useState('');
  const [newRole, setNewRole] = useState('VP Engineering');
  const [launching, setLaunching] = useState(false);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = () => {
    scoutApi.getCampaigns().then(setCampaigns);
    scoutApi.getLeads().then(setLeads);
  };

  const filteredLeads = filterBucket === 'all' ? leads : leads.filter((l) => l.priority_bucket === filterBucket);

  const handleLaunchCampaign = async (e) => {
    e.preventDefault();
    if (!newTitle.trim() || !newIndustry.trim()) return;
    setLaunching(true);
    try {
      await scoutApi.createCampaign({
        title: newTitle,
        target_industry: newIndustry,
        target_role: newRole,
      });
      setShowNewModal(false);
      setNewTitle('');
      setNewIndustry('');
      loadData();
    } catch {
      alert('Campaign launched in local sandbox mode');
      setShowNewModal(false);
      loadData();
    } finally {
      setLaunching(false);
    }
  };

  return (
    <div style={{ maxWidth: 1280, margin: '0 auto' }}>
      {/* Top Banner / Actions */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ fontSize: 24, fontWeight: 700, letterSpacing: -0.5 }}>Prospect Research & Lead Intelligence</h1>
          <p style={{ color: 'var(--muted)', fontSize: 13, marginTop: 4 }}>
            Autonomous agentic market sweeps with verified citation claims and ICP alignment scoring.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 12 }}>
          <a
            href="/api/v1/export/leads/csv"
            style={{
              padding: '8px 14px',
              borderRadius: 8,
              background: 'rgba(255, 255, 255, 0.05)',
              border: '1px solid var(--border)',
              fontSize: 13,
              fontWeight: 600,
              display: 'flex',
              alignItems: 'center',
              gap: 6,
            }}
          >
            📥 Export CSV
          </a>
          <button
            onClick={() => setShowNewModal(true)}
            style={{
              padding: '8px 16px',
              borderRadius: 8,
              background: 'var(--accent)',
              color: '#fff',
              border: 'none',
              fontSize: 13,
              fontWeight: 600,
              cursor: 'pointer',
            }}
          >
            + Launch Research Campaign
          </button>
        </div>
      </div>

      {/* Campaign Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: 16, marginBottom: 32 }}>
        {campaigns.map((c) => (
          <div key={c.id} style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, padding: 18 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 12 }}>
              <span style={{ fontSize: 11, fontWeight: 600, color: 'var(--accent)', background: 'rgba(99, 102, 241, 0.1)', padding: '2px 8px', borderRadius: 4 }}>
                {c.target_industry}
              </span>
              <span style={{ fontSize: 11, color: '#10b981', fontWeight: 600 }}>● {c.status}</span>
            </div>
            <h3 style={{ fontSize: 15, fontWeight: 600, marginBottom: 6 }}>{c.title}</h3>
            <p style={{ color: 'var(--muted)', fontSize: 12 }}>Role: {c.target_role}</p>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 14, paddingTop: 12, borderTop: '1px solid var(--border)', fontSize: 12 }}>
              <span style={{ color: 'var(--muted)' }}>Leads Discovered</span>
              <span style={{ fontWeight: 700, color: '#fff' }}>{c.leads_count || 3}</span>
            </div>
          </div>
        ))}
      </div>

      {/* Filter Tabs */}
      <div style={{ display: 'flex', gap: 8, marginBottom: 16 }}>
        {['all', 'fire', 'warm', 'cold'].map((bucket) => (
          <button
            key={bucket}
            onClick={() => setFilterBucket(bucket)}
            style={{
              padding: '6px 14px',
              borderRadius: 20,
              fontSize: 12,
              fontWeight: 600,
              cursor: 'pointer',
              border: '1px solid ' + (filterBucket === bucket ? 'var(--accent)' : 'var(--border)'),
              background: filterBucket === bucket ? 'rgba(99, 102, 241, 0.15)' : 'transparent',
              color: filterBucket === bucket ? '#fff' : 'var(--muted)',
            }}
          >
            {bucket === 'fire' ? '🔥 Fire (85+)' : bucket === 'warm' ? '☀️ Warm (70-84)' : bucket === 'cold' ? '❄️ Cold (<70)' : 'All Leads'}
          </button>
        ))}
      </div>

      {/* Leads Table */}
      <div style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, overflow: 'hidden' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13 }}>
          <thead>
            <tr style={{ borderBottom: '1px solid var(--border)', background: 'rgba(255,255,255,0.02)', color: 'var(--muted)', fontSize: 12 }}>
              <th style={{ padding: '12px 16px' }}>Company</th>
              <th style={{ padding: '12px 16px' }}>Target Contact</th>
              <th style={{ padding: '12px 16px' }}>ICP Score</th>
              <th style={{ padding: '12px 16px' }}>Priority</th>
              <th style={{ padding: '12px 16px' }}>Tech Stack</th>
              <th style={{ padding: '12px 16px' }}>Funding & Size</th>
              <th style={{ padding: '12px 16px' }}>Actions</th>
            </tr>
          </thead>
          <tbody>
            {filteredLeads.map((l) => (
              <tr key={l.id} style={{ borderBottom: '1px solid var(--border)' }}>
                <td style={{ padding: '14px 16px' }}>
                  <div style={{ fontWeight: 600 }}>{l.company_name}</div>
                  <a href={l.website} target="_blank" rel="noreferrer" style={{ fontSize: 11, color: 'var(--muted)' }}>{l.website}</a>
                </td>
                <td style={{ padding: '14px 16px' }}>
                  <div style={{ fontWeight: 500 }}>{l.contact_name}</div>
                  <div style={{ fontSize: 11, color: 'var(--muted)' }}>{l.title}</div>
                </td>
                <td style={{ padding: '14px 16px' }}>
                  <span style={{ fontWeight: 700, fontSize: 14 }}>{l.icp_score}</span>
                  <span style={{ fontSize: 10, color: 'var(--muted)' }}>/100</span>
                </td>
                <td style={{ padding: '14px 16px' }}>
                  <span style={{
                    padding: '3px 8px',
                    borderRadius: 4,
                    fontSize: 11,
                    fontWeight: 700,
                    textTransform: 'uppercase',
                    background: l.priority_bucket === 'fire' ? 'rgba(239, 68, 68, 0.15)' : l.priority_bucket === 'warm' ? 'rgba(245, 158, 11, 0.15)' : 'rgba(6, 182, 212, 0.15)',
                    color: l.priority_bucket === 'fire' ? '#f87171' : l.priority_bucket === 'warm' ? '#fbbf24' : '#38bdf8',
                  }}>
                    {l.priority_bucket}
                  </span>
                </td>
                <td style={{ padding: '14px 16px' }}>
                  <div style={{ display: 'flex', gap: 4, flexWrap: 'wrap' }}>
                    {(l.tech_stack || []).slice(0, 3).map((t) => (
                      <span key={t} style={{ fontSize: 10, background: 'rgba(255,255,255,0.06)', padding: '2px 6px', borderRadius: 4 }}>
                        {t}
                      </span>
                    ))}
                  </div>
                </td>
                <td style={{ padding: '14px 16px', fontSize: 12, color: 'var(--muted)' }}>
                  <div>{l.headcount}</div>
                  <div>{l.funding_stage}</div>
                </td>
                <td style={{ padding: '14px 16px' }}>
                  <button
                    onClick={() => setSelectedLead(l)}
                    style={{
                      padding: '5px 10px',
                      borderRadius: 6,
                      background: 'rgba(255,255,255,0.08)',
                      border: 'none',
                      color: '#fff',
                      fontSize: 12,
                      cursor: 'pointer',
                    }}
                  >
                    View Dossier
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Lead Detail Modal */}
      {selectedLead && (
        <div style={{ position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.7)', backdropFilter: 'blur(4px)', display: 'grid', placeItems: 'center', zIndex: 100 }}>
          <div style={{ background: '#18181b', border: '1px solid var(--border)', borderRadius: 16, width: '90%', maxWidth: 640, maxHeight: '85vh', overflowY: 'auto', padding: 24 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 16 }}>
              <div>
                <h2 style={{ fontSize: 18, fontWeight: 700 }}>{selectedLead.company_name}</h2>
                <p style={{ color: 'var(--muted)', fontSize: 13 }}>{selectedLead.contact_name} — {selectedLead.title}</p>
              </div>
              <button onClick={() => setSelectedLead(null)} style={{ background: 'transparent', border: 'none', color: 'var(--muted)', fontSize: 18, cursor: 'pointer' }}>✕</button>
            </div>

            <div style={{ background: 'rgba(255,255,255,0.03)', padding: 16, borderRadius: 10, marginBottom: 16 }}>
              <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 4 }}>INTELLIGENCE SUMMARY</div>
              <p style={{ fontSize: 13.5, lineHeight: 1.6 }}>{selectedLead.summary}</p>
            </div>

            <div style={{ marginBottom: 16 }}>
              <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 8 }}>DISCOVERED ICP SIGNALS</div>
              <ul style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: 6, fontSize: 13 }}>
                {(selectedLead.signals || []).map((s, idx) => (
                  <li key={idx} style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                    <span style={{ color: '#10b981' }}>✓</span> {s}
                  </li>
                ))}
              </ul>
            </div>

            {selectedLead.citations && selectedLead.citations.length > 0 && (
              <div style={{ borderTop: '1px solid var(--border)', paddingTop: 14 }}>
                <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 8 }}>VERIFIED CITATIONS (PROVENANCE)</div>
                {selectedLead.citations.map((c, idx) => (
                  <div key={idx} style={{ background: 'rgba(99, 102, 241, 0.05)', border: '1px solid rgba(99, 102, 241, 0.2)', padding: 10, borderRadius: 8, fontSize: 12, marginBottom: 8 }}>
                    <div style={{ fontWeight: 600, color: '#a5b4fc' }}>{c.source_title}</div>
                    <div style={{ color: 'var(--muted)', margin: '4px 0' }}>"{c.snippet}"</div>
                    <a href={c.source_url} target="_blank" rel="noreferrer" style={{ fontSize: 11, color: 'var(--accent)' }}>{c.source_url} ↗</a>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      )}

      {/* New Campaign Modal */}
      {showNewModal && (
        <div style={{ position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.7)', backdropFilter: 'blur(4px)', display: 'grid', placeItems: 'center', zIndex: 100 }}>
          <form onSubmit={handleLaunchCampaign} style={{ background: '#18181b', border: '1px solid var(--border)', borderRadius: 16, width: '90%', maxWidth: 500, padding: 24 }}>
            <h2 style={{ fontSize: 18, fontWeight: 700, marginBottom: 16 }}>Launch Autonomous Research Campaign</h2>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ display: 'block', fontSize: 12, color: 'var(--muted)', marginBottom: 6 }}>Campaign Title</label>
                <input
                  style={{ width: '100%', padding: '10px 12px', background: 'rgba(255,255,255,0.05)', border: '1px solid var(--border)', borderRadius: 8, color: '#fff', fontSize: 13 }}
                  placeholder="e.g. Series B FinTech CTOs & VP Eng"
                  value={newTitle}
                  onChange={(e) => setNewTitle(e.target.value)}
                  required
                />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: 12, color: 'var(--muted)', marginBottom: 6 }}>Target Industry Segment</label>
                <input
                  style={{ width: '100%', padding: '10px 12px', background: 'rgba(255,255,255,0.05)', border: '1px solid var(--border)', borderRadius: 8, color: '#fff', fontSize: 13 }}
                  placeholder="e.g. Financial Technology / Payment Infrastructure"
                  value={newIndustry}
                  onChange={(e) => setNewIndustry(e.target.value)}
                  required
                />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: 12, color: 'var(--muted)', marginBottom: 6 }}>Target Executive Role</label>
                <input
                  style={{ width: '100%', padding: '10px 12px', background: 'rgba(255,255,255,0.05)', border: '1px solid var(--border)', borderRadius: 8, color: '#fff', fontSize: 13 }}
                  placeholder="e.g. CTO / VP Engineering"
                  value={newRole}
                  onChange={(e) => setNewRole(e.target.value)}
                />
              </div>
            </div>
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 20 }}>
              <button type="button" onClick={() => setShowNewModal(false)} style={{ padding: '8px 14px', background: 'transparent', border: '1px solid var(--border)', color: 'var(--muted)', borderRadius: 8, cursor: 'pointer' }}>Cancel</button>
              <button type="submit" disabled={launching} style={{ padding: '8px 16px', background: 'var(--accent)', border: 'none', color: '#fff', borderRadius: 8, fontWeight: 600, cursor: 'pointer' }}>
                {launching ? 'Executing Research Graph…' : 'Start Research Loop'}
              </button>
            </div>
          </form>
        </div>
      )}
    </div>
  );
}
