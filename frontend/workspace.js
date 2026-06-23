// Workspace application JavaScript
const API_BASE = 'http://localhost:5000';
console.log('🚀 workspace.js loaded');

// Make functions globally accessible
window.loadAnalyticsDirectly = loadAnalyticsDirectly;

document.addEventListener('DOMContentLoaded', () => {
    console.log('📄 DOM loaded');
    
    // Navigation - This is where analytics gets triggered
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const view = this.dataset.view;
            console.log('🔄 Clicked nav:', view);
            
            // Update active state
            document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');

            // Show view
            document.querySelectorAll('.workspace-view').forEach(v => v.classList.remove('active'));
            const targetView = document.getElementById(view + '-view');
            if (targetView) {
                targetView.classList.add('active');
                console.log('✅ Showing view:', view);
            }

            // Load data based on view
            if (view === 'documents') {
                loadDocuments();
            } else if (view === 'analytics') {
                console.log('📊 ===== ANALYTICS TAB CLICKED =====');
                loadAnalyticsDirectly();
            } else if (view === 'dashboard') {
                loadDashboardStats();
            }
        });
    });

    // Upload modal
    const uploadBtn = document.getElementById('upload-btn');
    if (uploadBtn) {
        uploadBtn.addEventListener('click', () => {
            document.getElementById('upload-modal').classList.add('active');
        });
    }

    const modalClose = document.getElementById('modal-close');
    if (modalClose) {
        modalClose.addEventListener('click', () => {
            document.getElementById('upload-modal').classList.remove('active');
        });
    }

    const modal = document.getElementById('upload-modal');
    if (modal) {
        modal.addEventListener('click', (e) => {
            if (e.target === e.currentTarget) {
                modal.classList.remove('active');
            }
        });
    }

    // File upload
    const fileInput = document.getElementById('file-input');
    if (fileInput) {
        fileInput.addEventListener('change', handleFileUpload);
    }

    // Query
    const queryBtn = document.getElementById('query-btn');
    if (queryBtn) {
        queryBtn.addEventListener('click', handleQuery);
    }

    const clearQueryBtn = document.getElementById('clear-query-btn');
    if (clearQueryBtn) {
        clearQueryBtn.addEventListener('click', clearQuery);
    }

    const queryInput = document.getElementById('query-input');
    if (queryInput) {
        queryInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                handleQuery();
            }
        });
    }

    // Initial load
    loadDocuments();
    loadDashboardStats();
    
    // Pre-load analytics data in background
    setTimeout(() => {
        console.log('📊 Pre-loading analytics in background...');
        loadAnalyticsDirectly();
    }, 500);
    
    console.log('✅ Ready! Click "Analytics" tab to view data');
});

// ============== ANALYTICS FUNCTIONS ==============

async function loadAnalyticsDirectly() {
    console.log('📊 ===== LOADING ANALYTICS =====');
    
    // Show loading state
    const docChart = document.getElementById('document-types-chart');
    const queryChart = document.getElementById('query-performance-chart');
    const activity = document.getElementById('analytics-activity');
    
    if (docChart) {
        docChart.innerHTML = `
            <div style="text-align:center;padding:30px;color:#9CA3AF;">
                <div style="font-size:32px;margin-bottom:10px;">⏳</div>
                <p>Loading document analytics...</p>
            </div>
        `;
    }
    if (queryChart) {
        queryChart.innerHTML = `
            <div style="text-align:center;padding:30px;color:#9CA3AF;">
                <div style="font-size:32px;margin-bottom:10px;">⏳</div>
                <p>Loading query analytics...</p>
            </div>
        `;
    }
    
    try {
        // Fetch documents
        console.log('📄 Fetching documents from:', `${API_BASE}/api/documents`);
        const docRes = await fetch(`${API_BASE}/api/documents`);
        const docData = await docRes.json();
        console.log('📄 Documents response:', docData);
        
        // Fetch analyses
        console.log('📊 Fetching analyses from:', `${API_BASE}/api/analyses`);
        const analysisRes = await fetch(`${API_BASE}/api/analyses`);
        const analysisData = await analysisRes.json();
        console.log('📊 Analyses response:', analysisData);
        
        const documents = docData.documents || [];
        const analyses = analysisData.analyses || [];
        
        console.log(`📄 Found ${documents.length} documents, 📊 Found ${analyses.length} analyses`);
        
        // Update all analytics components
        updateAnalyticsStats(documents, analyses);
        renderDocumentTypesChart(documents);
        renderQueryPerformanceChart(analyses);
        renderActivityTimeline(documents, analyses);
        
        console.log('✅ Analytics loaded successfully!');
        
    } catch (error) {
        console.error('❌ Error loading analytics:', error);
        console.error('❌ Error details:', error.message);
        
        // Show error in charts
        if (docChart) {
            docChart.innerHTML = `
                <div style="text-align:center;padding:30px;color:#EF4444;">
                    <div style="font-size:32px;margin-bottom:10px;">❌</div>
                    <p>Error loading data</p>
                    <small style="color:#6B7280;">${error.message}</small>
                </div>
            `;
        }
        if (queryChart) {
            queryChart.innerHTML = `
                <div style="text-align:center;padding:30px;color:#EF4444;">
                    <div style="font-size:32px;margin-bottom:10px;">❌</div>
                    <p>Error loading data</p>
                    <small style="color:#6B7280;">${error.message}</small>
                </div>
            `;
        }
        showNotification('Failed to load analytics: ' + error.message, 'error');
    }
}

function updateAnalyticsStats(documents, analyses) {
    console.log('📊 Updating analytics stats...');
    
    // Update Total Documents
    const docsEl = document.getElementById('analytics-docs');
    if (docsEl) {
        docsEl.textContent = documents.length;
        console.log(`📊 Total Documents: ${documents.length}`);
    }
    
    // Update Total Queries
    const queriesEl = document.getElementById('analytics-queries');
    if (queriesEl) {
        queriesEl.textContent = analyses.length;
        console.log(`📊 Total Queries: ${analyses.length}`);
    }
    
    // Update Avg Confidence
    const confEl = document.getElementById('analytics-confidence');
    if (confEl) {
        if (analyses.length > 0) {
            const avgConfidence = analyses.reduce((sum, a) => sum + (a.confidence_score || 0), 0) / analyses.length;
            confEl.textContent = (avgConfidence * 100).toFixed(0) + '%';
            console.log(`📊 Avg Confidence: ${(avgConfidence * 100).toFixed(0)}%`);
        } else {
            confEl.textContent = '0%';
        }
    }
    
    // Update Avg Response Time
    const timeEl = document.getElementById('analytics-response-time');
    if (timeEl) {
        if (analyses.length > 0) {
            const avgTime = analyses.reduce((sum, a) => sum + (a.processing_time || 0), 0) / analyses.length;
            timeEl.textContent = avgTime.toFixed(1) + 's';
            console.log(`📊 Avg Response Time: ${avgTime.toFixed(1)}s`);
        } else {
            timeEl.textContent = '0s';
        }
    }
}

function renderDocumentTypesChart(documents) {
    const container = document.getElementById('document-types-chart');
    if (!container) {
        console.warn('⚠️ document-types-chart container not found');
        return;
    }
    
    console.log('📊 Rendering document types chart for', documents.length, 'documents');
    
    if (documents.length === 0) {
        container.innerHTML = `
            <div style="text-align:center;padding:30px;color:#9CA3AF;">
                <div style="font-size:40px;margin-bottom:10px;">📄</div>
                <p>No documents uploaded yet</p>
                <small>Upload documents to see analytics</small>
            </div>
        `;
        return;
    }
    
    // Count document types
    const typeCount = {};
    documents.forEach(doc => {
        const type = doc.file_type || 'unknown';
        typeCount[type] = (typeCount[type] || 0) + 1;
    });
    
    const maxCount = Math.max(...Object.values(typeCount));
    const colors = ['#0066FF', '#7C3AED', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899', '#14B8A6'];
    
    let html = `
        <div style="padding:5px;">
            <div style="margin-bottom:16px;font-size:14px;color:#6B7280;">
                <strong>Total:</strong> ${documents.length} document${documents.length > 1 ? 's' : ''}
            </div>
            <div style="display:flex;flex-direction:column;gap:10px;">
    `;
    
    let colorIndex = 0;
    const sortedTypes = Object.entries(typeCount).sort((a, b) => b[1] - a[1]);
    
    for (const [type, count] of sortedTypes) {
        const percentage = maxCount > 0 ? (count / maxCount) * 100 : 0;
        const color = colors[colorIndex % colors.length];
        const icon = getFileIcon(type);
        
        html += `
            <div style="display:flex;align-items:center;gap:12px;">
                <span style="font-size:20px;width:30px;text-align:center;">${icon}</span>
                <div style="flex:1;">
                    <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:2px;">
                        <span style="font-weight:500;">${type.toUpperCase()}</span>
                        <span style="color:#6B7280;">${count} file${count > 1 ? 's' : ''}</span>
                    </div>
                    <div style="width:100%;height:8px;background:#F3F4F6;border-radius:4px;overflow:hidden;">
                        <div style="width:${percentage}%;height:100%;background:${color};border-radius:4px;transition:width 0.5s ease;"></div>
                    </div>
                </div>
            </div>
        `;
        colorIndex++;
    }
    
    html += `</div></div>`;
    container.innerHTML = html;
    console.log('✅ Document types chart rendered');
}

function renderQueryPerformanceChart(analyses) {
    const container = document.getElementById('query-performance-chart');
    if (!container) {
        console.warn('⚠️ query-performance-chart container not found');
        return;
    }
    
    console.log('📊 Rendering query performance chart for', analyses.length, 'analyses');
    
    if (analyses.length === 0) {
        container.innerHTML = `
            <div style="text-align:center;padding:30px;color:#9CA3AF;">
                <div style="font-size:40px;margin-bottom:10px;">📊</div>
                <p>No queries yet</p>
                <small>Ask questions to see performance analytics</small>
            </div>
        `;
        return;
    }
    
    // Sort by date (newest first) and take last 10
    const sortedAnalyses = [...analyses].sort((a, b) => 
        new Date(b.created_at) - new Date(a.created_at)
    );
    const recentAnalyses = sortedAnalyses.slice(0, 10);
    
    // Calculate stats
    const totalQueries = analyses.length;
    const avgConfidence = analyses.reduce((sum, a) => sum + (a.confidence_score || 0), 0) / analyses.length;
    const avgTime = analyses.reduce((sum, a) => sum + (a.processing_time || 0), 0) / analyses.length;
    
    let html = `
        <div style="padding:5px;">
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:16px;">
                <div style="background:#F9FAFB;padding:12px;border-radius:8px;text-align:center;">
                    <div style="font-size:20px;font-weight:700;color:#0066FF;">${totalQueries}</div>
                    <div style="font-size:12px;color:#6B7280;">Total Queries</div>
                </div>
                <div style="background:#F9FAFB;padding:12px;border-radius:8px;text-align:center;">
                    <div style="font-size:20px;font-weight:700;color:${avgConfidence > 0.7 ? '#10B981' : '#F59E0B'};">
                        ${(avgConfidence * 100).toFixed(0)}%
                    </div>
                    <div style="font-size:12px;color:#6B7280;">Avg Confidence</div>
                </div>
                <div style="background:#F9FAFB;padding:12px;border-radius:8px;text-align:center;">
                    <div style="font-size:20px;font-weight:700;color:#F59E0B;">
                        ${avgTime.toFixed(1)}s
                    </div>
                    <div style="font-size:12px;color:#6B7280;">Avg Response Time</div>
                </div>
            </div>
            
            <div style="margin-top:12px;">
                <div style="font-size:14px;font-weight:600;margin-bottom:8px;">📋 Recent Queries</div>
                <div style="display:flex;flex-direction:column;gap:6px;max-height:220px;overflow-y:auto;">
    `;
    
    recentAnalyses.forEach((analysis) => {
        const confidence = (analysis.confidence_score || 0) * 100;
        const color = confidence > 70 ? '#10B981' : confidence > 40 ? '#F59E0B' : '#EF4444';
        const queryText = analysis.query || 'Unknown query';
        const shortenedQuery = queryText.length > 60 ? queryText.substring(0, 60) + '...' : queryText;
        const time = new Date(analysis.created_at);
        const timeStr = time.toLocaleString();
        
        html += `
            <div style="padding:8px 12px;background:#F9FAFB;border-radius:6px;border-left:3px solid ${color};">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                    <span style="font-weight:500;font-size:13px;flex:1;">💬 ${shortenedQuery}</span>
                    <span style="color:${color};font-weight:600;font-size:13px;white-space:nowrap;">${confidence.toFixed(0)}%</span>
                </div>
                <div style="font-size:11px;color:#9CA3AF;margin-top:2px;">
                    ${timeStr} • ⏱️ ${analysis.processing_time?.toFixed(1)}s
                </div>
            </div>
        `;
    });
    
    html += `</div></div></div>`;
    container.innerHTML = html;
    console.log('✅ Query performance chart rendered');
}

function renderActivityTimeline(documents, analyses) {
    const container = document.getElementById('analytics-activity');
    if (!container) {
        console.warn('⚠️ analytics-activity container not found');
        return;
    }
    
    console.log('📊 Rendering activity timeline...');
    
    // Combine and sort activities
    const activities = [];
    
    documents.forEach(doc => {
        activities.push({
            icon: '📄',
            title: `Uploaded: ${doc.filename}`,
            time: doc.created_at,
            detail: `${doc.file_type?.toUpperCase() || 'FILE'} • ${formatFileSize(doc.file_size)}`
        });
    });
    
    analyses.forEach(analysis => {
        const q = (analysis.query || '').substring(0, 40);
        activities.push({
            icon: '💬',
            title: `Query: ${q}${(analysis.query || '').length > 40 ? '...' : ''}`,
            time: analysis.created_at,
            detail: `Confidence: ${((analysis.confidence_score || 0) * 100).toFixed(0)}% • ⏱️ ${analysis.processing_time?.toFixed(1)}s`
        });
    });
    
    // Sort by time (newest first)
    activities.sort((a, b) => new Date(b.time) - new Date(a.time));
    
    if (activities.length === 0) {
        container.innerHTML = `
            <div style="text-align:center;padding:20px;color:#9CA3AF;">
                No activity yet. Upload documents or ask questions to see activity here.
            </div>
        `;
        return;
    }
    
    // Show last 10 activities
    const recentActivities = activities.slice(0, 10);
    
    let html = '';
    recentActivities.forEach(activity => {
        const time = new Date(activity.time);
        const timeStr = time.toLocaleString();
        
        html += `
            <div class="activity-item" style="display:flex;align-items:center;padding:10px 0;border-bottom:1px solid #F3F4F6;">
                <span style="font-size:20px;margin-right:12px;">${activity.icon}</span>
                <div style="flex:1;">
                    <div style="font-size:14px;font-weight:500;">${activity.title}</div>
                    <div style="font-size:12px;color:#6B7280;">${activity.detail}</div>
                </div>
                <div style="font-size:12px;color:#9CA3AF;white-space:nowrap;margin-left:12px;">${timeStr}</div>
            </div>
        `;
    });
    
    container.innerHTML = html;
    console.log('✅ Activity timeline rendered');
}

// ============== DOCUMENT FUNCTIONS ==============

async function loadDocuments() {
    console.log('📄 Loading documents...');
    try {
        const response = await fetch(`${API_BASE}/api/documents`);
        const data = await response.json();
        window.documents = data.documents || [];
        console.log('📄 Loaded', window.documents.length, 'documents');
        renderDocuments();
    } catch (error) {
        console.error('Error loading documents:', error);
        showNotification('Failed to load documents.', 'error');
    }
}

function renderDocuments() {
    const grid = document.getElementById('document-grid');
    if (!grid) return;
    
    const docs = window.documents || [];
    if (docs.length === 0) {
        grid.innerHTML = `
            <div class="document-card" style="grid-column:1/-1;text-align:center;padding:48px;">
                <div style="font-size:48px;margin-bottom:16px;">📄</div>
                <h3>No documents yet</h3>
                <p style="color:#6B7280;">Upload your first document to get started</p>
                <button class="btn-primary" style="margin-top:16px;" onclick="document.getElementById('upload-btn').click()">
                    Upload Document
                </button>
            </div>
        `;
        return;
    }
    
    grid.innerHTML = docs.map(doc => `
        <div class="document-card" style="background:white;padding:16px;border-radius:8px;border:1px solid #E5E7EB;">
            <div style="font-size:32px;margin-bottom:8px;">${getFileIcon(doc.file_type)}</div>
            <div style="font-weight:600;font-size:14px;word-break:break-word;">${doc.filename}</div>
            <div style="font-size:12px;color:#6B7280;margin:4px 0;">${formatFileSize(doc.file_size)} • ${new Date(doc.created_at).toLocaleDateString()}</div>
            <span style="display:inline-block;padding:2px 10px;border-radius:12px;font-size:11px;font-weight:500;background:${doc.status === 'processed' ? '#D1FAE5' : '#FEF3C7'};color:${doc.status === 'processed' ? '#065F46' : '#92400E'};">${doc.status}</span>
            <div style="margin-top:8px;">
                <button onclick="deleteDocument(${doc.id})" style="padding:4px 12px;border:1px solid #EF4444;background:white;color:#EF4444;border-radius:4px;cursor:pointer;font-size:12px;">Delete</button>
            </div>
        </div>
    `).join('');
}

async function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const progressFill = document.getElementById('progress-fill');
    const progressText = document.getElementById('progress-text');
    const progressContainer = document.getElementById('upload-progress');
    
    progressContainer.style.display = 'block';
    progressFill.style.width = '0%';
    progressText.textContent = '0%';
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const xhr = new XMLHttpRequest();
        
        xhr.upload.addEventListener('progress', (e) => {
            if (e.lengthComputable) {
                const percent = Math.round((e.loaded / e.total) * 100);
                progressFill.style.width = percent + '%';
                progressText.textContent = percent + '%';
            }
        });
        
        xhr.addEventListener('load', () => {
            if (xhr.status === 200) {
                showNotification('Document uploaded successfully!', 'success');
                loadDocuments();
                loadDashboardStats();
                document.getElementById('upload-modal').classList.remove('active');
                document.getElementById('file-input').value = '';
                setTimeout(() => { progressContainer.style.display = 'none'; }, 1000);
                // Refresh analytics
                loadAnalyticsDirectly();
            } else {
                const data = JSON.parse(xhr.responseText);
                showNotification('Upload failed: ' + data.error, 'error');
                progressContainer.style.display = 'none';
            }
        });
        
        xhr.addEventListener('error', () => {
            showNotification('Upload failed. Please try again.', 'error');
            progressContainer.style.display = 'none';
        });
        
        xhr.open('POST', `${API_BASE}/api/documents/upload`);
        xhr.send(formData);
    } catch (e) {
        showNotification('Error: ' + e.message, 'error');
        progressContainer.style.display = 'none';
    }
}

async function deleteDocument(id) {
    if (!confirm('Delete this document?')) return;
    try {
        await fetch(`${API_BASE}/api/documents/${id}`, { method: 'DELETE' });
        showNotification('Document deleted', 'success');
        loadDocuments();
        loadDashboardStats();
        loadAnalyticsDirectly();
    } catch (e) { showNotification('Error: ' + e.message, 'error'); }
}

// ============== QUERY FUNCTIONS ==============

async function handleQuery() {
    const input = document.getElementById('query-input');
    const query = input.value.trim();
    if (!query) {
        showNotification('Please enter a question', 'warning');
        return;
    }
    
    const area = document.getElementById('query-response');
    area.innerHTML = `
        <div style="text-align:center;padding:20px;">
            <div class="loading-spinner"></div>
            <p>Processing your question...</p>
        </div>
    `;
    
    try {
        const res = await fetch(`${API_BASE}/api/query`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query })
        });
        
        const data = await res.json();
        if (data.success) {
            area.innerHTML = `
                <div style="padding:10px;">
                    <h3>💡 Answer</h3>
                    <p style="line-height:1.6;">${data.answer}</p>
                    <div style="margin-top:10px;font-size:13px;color:#6B7280;">
                        Confidence: ${((data.confidence_score || 0) * 100).toFixed(0)}%
                        ${data.processing_time ? `• ⏱️ ${data.processing_time.toFixed(2)}s` : ''}
                    </div>
                    ${data.contexts && data.contexts.length > 0 ? `
                        <div style="margin-top:10px;font-size:12px;color:#6B7280;">
                            <strong>Sources:</strong> ${data.contexts.length} references
                        </div>
                    ` : ''}
                </div>
            `;
            loadDashboardStats();
            loadAnalyticsDirectly();
        } else {
            area.innerHTML = `<div style="padding:10px;color:#EF4444;">Error: ${data.error}</div>`;
        }
    } catch (e) {
        area.innerHTML = `<div style="padding:10px;color:#EF4444;">Error: ${e.message}</div>`;
    }
}

function clearQuery() {
    document.getElementById('query-input').value = '';
    document.getElementById('query-response').innerHTML = `
        <div style="text-align:center;padding:30px;color:#9CA3AF;">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="margin:0 auto 10px;">
                <circle cx="11" cy="11" r="8"/>
                <path d="M21 21L16.65 16.65"/>
            </svg>
            <p>Ask a question to get started</p>
        </div>
    `;
}

// ============== DASHBOARD FUNCTIONS ==============

async function loadDashboardStats() {
    try {
        const docRes = await fetch(`${API_BASE}/api/documents`);
        const docData = await docRes.json();
        document.getElementById('total-documents').textContent = docData.count || 0;
        
        const analysisRes = await fetch(`${API_BASE}/api/analyses`);
        const analysisData = await analysisRes.json();
        document.getElementById('total-analyses').textContent = analysisData.count || 0;
        
        if (analysisData.analyses && analysisData.analyses.length > 0) {
            const avg = analysisData.analyses.reduce((s, a) => s + (a.confidence_score || 0), 0) / analysisData.analyses.length;
            document.getElementById('avg-confidence').textContent = (avg * 100).toFixed(0) + '%';
            
            const avgTime = analysisData.analyses.reduce((s, a) => s + (a.processing_time || 0), 0) / analysisData.analyses.length;
            document.getElementById('processing-time').textContent = avgTime.toFixed(1) + 's';
        }
        
        const activityList = document.getElementById('activity-list');
        if (analysisData.analyses && analysisData.analyses.length > 0) {
            activityList.innerHTML = analysisData.analyses.slice(0, 5).map(a => `
                <div style="padding:10px;border-bottom:1px solid #F3F4F6;">
                    <div style="font-weight:500;">Q: ${a.query}</div>
                    <div style="font-size:12px;color:#6B7280;">
                        ${new Date(a.created_at).toLocaleString()} • Confidence: ${(a.confidence_score * 100).toFixed(0)}%
                    </div>
                </div>
            `).join('');
        } else {
            activityList.innerHTML = '<div style="padding:10px;color:#9CA3AF;">No recent activity</div>';
        }
    } catch (e) { console.error(e); }
}

// ============== HELPER FUNCTIONS ==============

function getFileIcon(type) {
    const icons = {
        'pdf': '📄', 'docx': '📝', 'txt': '📃', 'csv': '📊',
        'xlsx': '📊', 'pptx': '📽️', 'html': '🌐', 'json': '📋',
        'xml': '📋', 'md': '📝'
    };
    return icons[type] || '📄';
}

function formatFileSize(bytes) {
    if (!bytes || bytes < 1024) return (bytes || 0) + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
}

function showNotification(message, type = 'info') {
    const colors = {
        success: '#10B981',
        error: '#EF4444',
        warning: '#F59E0B',
        info: '#0066FF'
    };
    
    const toast = document.createElement('div');
    toast.style.cssText = `
        position: fixed;
        bottom: 24px;
        right: 24px;
        padding: 12px 20px;
        border-radius: 8px;
        background: ${colors[type] || colors.info};
        color: white;
        font-weight: 500;
        font-size: 14px;
        z-index: 9999;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        animation: slideUp 0.3s ease;
        max-width: 400px;
    `;
    toast.textContent = message;
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transition = 'opacity 0.3s ease';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// Add CSS for loading spinner and animations
const style = document.createElement('style');
style.textContent = `
    .loading-spinner {
        border: 3px solid #F3F4F6;
        border-top: 3px solid #0066FF;
        border-radius: 50%;
        width: 32px;
        height: 32px;
        animation: spin 1s linear infinite;
        margin: 0 auto 10px;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    @keyframes slideUp {
        from { transform: translateY(20px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }
`;
document.head.appendChild(style);

console.log('✅ workspace.js loaded successfully!');
console.log('📊 Click "Analytics" tab to view data');
console.log('📝 To test, upload a document and ask a question');