declare global {
  interface Window {
    NG_APP_API_URL?: string;
  }
}

export const API_URL = window.NG_APP_API_URL || 'http://localhost:8000';
