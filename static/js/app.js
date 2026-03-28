const PROVIDERS = {
    'volcano_engine': { name: 'Volcengine', real: false },
    'openai': { name: 'OpenAI', real: false },
    'tencent': { name: 'Tencent', real: false },
    'alibaba': { name: 'Alibaba', real: false },
    'baidu': { name: 'Baidu', real: false }
};

async function loadAllData() {
    await Promise.all([
        loadProviders(),
        loadModels(),
        loadRecommendations()
    ]);
    updateLastUpdated();
}

async function loadProviders() {
    const container = document.getElementById('providers-row');
    container.innerHTML = '';

    for (const [id, info] of Object.entries(PROVIDERS)) {
        let usage = { percent: 0, used: 0, total: 0 };

        try {
            const res = await fetch(`/api/${id}/usage`);
            const data = await res.json();
            if (!data.error) {
                usage = { percent: data.percent || 0, used: data.used || 0, total: data.total || 0 };
            }
        } catch (e) {}

        const status = getStatus(usage.percent);
        const colorClass = status === 'exhausted' ? 'exhausted' : status === 'warning' ? 'warning' : status === 'danger' ? 'danger' : '';

        container.innerHTML += `
            <div class="provider-chip ${colorClass}">
                <div class="provider-name">${info.name}</div>
                <div class="provider-bar">
                    <div class="provider-bar-fill ${colorClass}" style="width: ${Math.min(usage.percent, 100)}%"></div>
                </div>
                <div class="provider-stats">
                    <span>${formatNum(usage.used)}</span>
                    <span>${usage.percent.toFixed(1)}%</span>
                </div>
            </div>
        `;
    }
}

async function loadModels() {
    const container = document.getElementById('models-grid');
    const providersData = {};

    for (const [id, info] of Object.entries(PROVIDERS)) {
        try {
            const res = await fetch(`/api/${id}/models?type=enabled`);
            const data = await res.json();

            if (data.models && data.models.length > 0) {
                const usageRes = await fetch(`/api/${id}/usage`);
                const usageData = await usageRes.json();

                providersData[id] = {
                    name: info.name,
                    real: info.real,
                    models: data.models.map(m => {
                        const quota = m.quota || 1000000000;
                        const used = m.used || 0;
                        const percent = (used / quota) * 100;
                        const status = m.status || getStatus(percent);
                        return { ...m, quota, used, percent, status };
                    }),
                    totalUsage: usageData.total || 0,
                    totalUsed: usageData.used || 0
                };
            }
        } catch (e) {}
    }

    let html = '';
    for (const [id, provider] of Object.entries(providersData)) {
        const totalPercent = provider.totalUsage > 0 ? (provider.totalUsed / provider.totalUsage) * 100 : 0;
        const status = getStatus(totalPercent);
        const statusClass = status === 'exhausted' ? 'exhausted' : status === 'warning' ? 'warning' : '';

        html += `
            <div class="provider-section">
                <div class="provider-section-header">
                    <span class="provider-section-title">${provider.name}</span>
                    <span class="provider-section-meta">${provider.models.length} models · ${totalPercent.toFixed(1)}%</span>
                </div>
                <div class="models-list">
        `;

        for (const model of provider.models) {
            const modelStatus = model.status || getStatus(model.percent);
            const modelClass = modelStatus === 'exhausted' ? 'exhausted' : '';

            html += `
                <div class="model-item ${modelClass}">
                    <div class="model-info">
                        <span class="model-name">${model.name}</span>
                        <div class="model-bar">
                            <div class="model-bar-fill ${modelStatus}" style="width: ${Math.min(model.percent, 100)}%"></div>
                        </div>
                    </div>
                    <div class="model-stats">
                        <span class="model-usage ${modelClass}">${model.percent.toFixed(1)}%</span>
                        <span class="model-quota">${formatNum(model.used)} / ${formatNum(model.quota)}</span>
                    </div>
                </div>
            `;
        }

        html += '</div></div>';
    }

    container.innerHTML = html || '<div style="padding:20px;color:#444">No models</div>';
}

async function loadRecommendations() {
    const container = document.getElementById('recommend-grid');

    try {
        const res = await fetch('/api/recommendations?provider=volcano_engine');
        const data = await res.json();
        const recs = data.recommendations || [];

        container.innerHTML = recs.map(m => `
            <div class="recommend-card">
                <div class="recommend-name">${m.name}</div>
                <div class="recommend-quota">${formatNum(m.free_quota || 0)} free</div>
                <div class="recommend-desc">${m.description || ''}</div>
            </div>
        `).join('') || '<div style="padding:10px;color:#444">No recommendations</div>';
    } catch (e) {
        container.innerHTML = '<div style="padding:10px;color:#444">Failed to load</div>';
    }
}

function getStatus(percent) {
    if (percent >= 100) return 'exhausted';
    if (percent >= 80) return 'warning';
    if (percent >= 60) return 'danger';
    return 'normal';
}

function formatNum(n) {
    if (n >= 1e9) return (n / 1e9).toFixed(1) + 'B';
    if (n >= 1e6) return (n / 1e6).toFixed(1) + 'M';
    if (n >= 1e3) return (n / 1e3).toFixed(1) + 'K';
    return String(n);
}

function updateLastUpdated() {
    const now = new Date();
    document.getElementById('last-updated').textContent =
        now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
}

async function refreshAll() {
    await loadAllData();
}

document.addEventListener('DOMContentLoaded', loadAllData);
