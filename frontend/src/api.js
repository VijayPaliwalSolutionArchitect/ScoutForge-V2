import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
});

export const scoutApi = {
  async getCampaigns(tenantId = 'acme-growth') {
    try {
      const { data } = await api.get(`/v1/campaigns/?tenant_id=${tenantId}`);
      return data;
    } catch {
      return [
        { id: 'camp-01', title: 'Series B FinTech CTOs & Engineering Leads', target_industry: 'Financial Technology', target_role: 'CTO / Head of Engineering', status: 'completed', progress_pct: 100, leads_count: 3 },
        { id: 'camp-02', title: 'AI Infrastructure & MLOps Decision Makers', target_industry: 'Artificial Intelligence', target_role: 'VP Infrastructure / AI Platform', status: 'completed', progress_pct: 100, leads_count: 2 },
      ];
    }
  },

  async createCampaign(payload) {
    const { data } = await api.post('/v1/campaigns/', payload);
    return data;
  },

  async getLeads(campaignId = null, tenantId = 'acme-growth') {
    try {
      const url = campaignId ? `/v1/leads/?campaign_id=${campaignId}&tenant_id=${tenantId}` : `/v1/leads/?tenant_id=${tenantId}`;
      const { data } = await api.get(url);
      return data;
    } catch {
      return [];
    }
  },

  async getReports(tenantId = 'acme-growth') {
    try {
      const { data } = await api.get(`/v1/reports/?tenant_id=${tenantId}`);
      return data;
    } catch {
      return [];
    }
  },

  async getWatchlists(tenantId = 'acme-growth') {
    try {
      const { data } = await api.get(`/v1/watchlists/?tenant_id=${tenantId}`);
      return data;
    } catch {
      return [];
    }
  },

  async createWatchlist(payload) {
    const { data } = await api.post('/v1/watchlists/', payload);
    return data;
  },

  async getAdminStats(tenantId = 'acme-growth') {
    try {
      const { data } = await api.get(`/v1/admin/stats?tenant_id=${tenantId}`);
      return data;
    } catch {
      return { active_campaigns: 2, total_leads_enriched: 5, fire_leads_count: 3, current_spend_usd: 12.45, monthly_budget_usd: 200.0 };
    }
  },

  async getAdminSettings() {
    const { data } = await api.get('/v1/admin/settings');
    return data;
  },

  async getModelRegistry() {
    const { data } = await api.get('/v1/admin/models');
    return data;
  },

  async getTools(tenantId = 'acme-growth') {
    const { data } = await api.get(`/v1/admin/tools?tenant_id=${tenantId}`);
    return data;
  },

  async toggleTool(toolName, enabled, tenantId = 'acme-growth') {
    const { data } = await api.post(`/v1/admin/tools/toggle?tenant_id=${tenantId}`, { tool_name: toolName, enabled });
    return data;
  },

  async getAgents(tenantId = 'acme-growth') {
    const { data } = await api.get(`/v1/admin/agents?tenant_id=${tenantId}`);
    return data;
  },

  async updateAgent(payload, tenantId = 'acme-growth') {
    const { data } = await api.post(`/v1/admin/agents/update?tenant_id=${tenantId}`, payload);
    return data;
  },

  async getTraces(tenantId = 'acme-growth') {
    const { data } = await api.get(`/v1/admin/traces?tenant_id=${tenantId}`);
    return data;
  },
};
export default api;
