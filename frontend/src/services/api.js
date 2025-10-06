const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

class ApiService {
  async request(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    
    const config = {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    };

    if (options.body) {
      config.body = JSON.stringify(options.body);
    }

    const response = await fetch(url, config);
    
    if (!response.ok) {
      throw new Error(`API Error: ${response.status}`);
    }

    return response.json();
  }

  async getRecommendations(userProfile) {
    return this.request('/recommend', {
      method: 'POST',
      body: {
        user_profile: userProfile,
        num_recommendations: 3
      }
    });
  }

  async getSegments() {
    return this.request('/segments');
  }

  async getMarketInsights() {
    return this.request('/market-insights');
  }

  async predictSpending(userData) {
    return this.request('/predict/spending', {
      method: 'POST',
      body: userData
    });
  }

  async checkHealth() {
    return this.request('/health');
  }
}

const api = new ApiService();
export default api;