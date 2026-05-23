import axios from 'axios';
import useStore from '../store/useStore';

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const store = useStore.getState();
    if (error.response) {
      let detail = error.response.data?.detail || error.message;
      if (typeof detail === 'object') {
        detail = JSON.stringify(detail);
      }
      const msg = `API Error: [${error.response.status}] ${detail}`;
      console.error(msg);
      store.addNotification(msg, 'error');
    } else {
      console.error('API Error: Network or CORS issue', error.message);
      store.addNotification('Network or CORS issue. Ensure FastAPI is running on port 8000.', 'error');
    }
    return Promise.reject(error);
  }
);

export default apiClient;
