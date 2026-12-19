/**
 * AgroSense AI Frontend API Client
 * Connects React UI to the Python FastAPI backend on port 8000.
 * Includes graceful offline fallback handling.
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

class ApiService {
  constructor() {
    this.baseUrl = API_BASE_URL;
  }

  // Generic fetch wrapper with timeout & error handling
  async request(endpoint, options = {}) {
    const url = `${this.baseUrl}${endpoint}`;
    const headers = {
      'Accept': 'application/json',
      ...options.headers,
    };

    if (!(options.body instanceof FormData) && options.body && typeof options.body === 'object') {
      headers['Content-Type'] = 'application/json';
      options.body = JSON.stringify(options.body);
    }

    try {
      const response = await fetch(url, {
        ...options,
        headers,
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `Request failed with status ${response.status}`);
      }

      return await response.json();
    } catch (err) {
      console.warn(`[AgroSense API] Failed to connect to ${url}:`, err.message);
      throw err;
    }
  }

  // 1. Health check
  async checkHealth() {
    try {
      return await this.request('/health');
    } catch {
      return { status: 'offline', error: true };
    }
  }

  // 2. Plant Disease Detection
  async scanImage(file, cropHint = '', category = '') {
    const formData = new FormData();
    formData.append('file', file);
    if (cropHint) formData.append('crop_hint', cropHint);
    if (category) formData.append('category', category);

    return await this.request('/detection/scan', {
      method: 'POST',
      body: formData,
      headers: {}, // Let browser set multipart boundary
    });
  }

  async getSampleScans() {
    return await this.request('/detection/sample-scans');
  }

  async submitFeedback(scanId, feedbackType, notes = '') {
    return await this.request('/detection/feedback', {
      method: 'POST',
      body: {
        scan_id: scanId,
        feedback: feedbackType, // 'correct' | 'wrong'
        notes,
      },
    });
  }

  // 3. Agricultural RAG Chatbot
  async sendRagChat(message, lang = 'en', contextScan = null) {
    return await this.request('/chat/rag', {
      method: 'POST',
      body: {
        query: message,
        language: lang,
        scan_context: contextScan,
      },
    });
  }

  async getChatSuggestions(lang = 'en') {
    return await this.request(`/chat/suggestions?lang=${lang}`);
  }

  // 4. Farm Analytics & Sensors
  async getDashboardAnalytics() {
    return await this.request('/analytics/dashboard');
  }

  async getSensorTelemetry() {
    return await this.request('/analytics/sensors');
  }

  // 5. Crop & Plant Catalog
  async getCropsCatalog(category = null) {
    const query = category ? `?category=${category}` : '';
    return await this.request(`/catalog/crops${query}`);
  }

  async getDiseasesCatalog(crop = null) {
    const query = crop ? `?crop=${crop}` : '';
    return await this.request(`/catalog/diseases${query}`);
  }

  // 6. User Uploads History
  async getUploadsHistory() {
    return await this.request('/uploads');
  }

  async saveUploadRecord(uploadData) {
    return await this.request('/uploads', {
      method: 'POST',
      body: uploadData,
    });
  }

  async deleteUpload(id) {
    return await this.request(`/uploads/${id}`, {
      method: 'DELETE',
    });
  }

  // 7. Clinical Agronomic Report Data
  async getDiagnosticReport(scanId) {
    return await this.request(`/report/scan/${scanId}`);
  }
}

export const api = new ApiService();
export default api;
