import React, { useState, useEffect } from 'react';
import { scoutApi } from '../api';

export default function WatchlistsPage() {
  const [watchlists, setWatchlists] = useState([]);
  const [name, setName] = useState('');
  const [terms, setTerms] = useState('');
  const [cadence, setCadence] = useState('daily');

  useEffect(() => {
    scoutApi.getWatchlists().then(setWatchlists);
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    if (!name || !terms) return;
    await scoutApi.createWatchlist({ name, query_terms: terms, cadence });
    setName('');
    setTerms('');
    scoutApi.getWatchlists().then(setWatchlists);
  };

  return (
    <div style={{ maxWidth: 1000, margin: '0 auto' }}>
      <h1 style={{ fontSize: 22, fontWeight: 700, marginBottom: 6 }}>Continuous Watchlists & Re-Research</h1>
      <p style={{ color: 'var(--muted)', fontSize: 13, marginBottom: 24 }}>
        Automated cron schedules re-evaluating market signals, leadership departures, and funding announcements.
      </p>

      {/* New Watchlist Form */}
      <form onSubmit={handleCreate} style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 12, padding: 20, marginBottom: 28 }}>
        <h3 style={{ fontSize: 14, fontWeight: 600, marginBottom: 12 }}>+ New Automated Watchlist</h3>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 160px auto', gap: 12 }}>
          <input
            style={{ padding: '8px 12px', background: 'rgba(255,255,255,0.05)', border: '1px solid var(--border)', borderRadius: 6, color: '#fff', fontSize: 13 }}
            placeholder="Watchlist Name (e.g. AI Unicorn Hiring)"
            value={name}
            onChange={(e) => setName(e.target.value)}
            required
          />
          <input
            style={{ padding: '8px 12px', background: 'rgba(255,255,255,0.05)', border: '1px solid var(--border)', borderRadius: 6, color: '#fff', fontSize: 13 }}
            placeholder="Keywords (e.g. series B, hiring VP eng)"
            value={terms}
            onChange={(e) => setTerms(e.target.value)}
            required
          />
          <select
            style={{ padding: '8px 12px', background: '#181820', border: '1px solid var(--border)', borderRadius: 6, color: '#fff', fontSize: 13 }}
            value={cadence}
            onChange={(e) => setCadence(e.target.value)}
          >
            <option value="daily">Daily Cron</option>
            <option value="weekly">Weekly Cron</option>
          </select>
          <button type="submit" style={{ padding: '8px 16px', background: 'var(--accent)', border: 'none', color: '#fff', borderRadius: 6, fontWeight: 600, cursor: 'pointer' }}>
            Add
          </button>
        </div>
      </form>

      {/* List */}
      <div style={{ display: 'grid', gap: 12 }}>
        {watchlists.map((w) => (
          <div key={w.id} style={{ background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 10, padding: 16, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <div style={{ fontWeight: 600, fontSize: 15 }}>{w.name}</div>
              <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 2 }}>Terms: {w.query_terms}</div>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
              <span style={{ fontSize: 11, background: 'rgba(255,255,255,0.06)', padding: '3px 8px', borderRadius: 6 }}>Cadence: {w.cadence}</span>
              <span style={{ fontSize: 12, color: '#10b981', fontWeight: 600 }}>Active</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
