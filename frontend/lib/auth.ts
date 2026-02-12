// Auth helpers for setting and getting JWT

const JWT_TOKEN_KEY = 'jwt_token';

export const setAuthToken = (token: string) => {
  localStorage.setItem(JWT_TOKEN_KEY, token);
};

export const getAuthToken = (): string | null => {
  return typeof window !== 'undefined' ? localStorage.getItem(JWT_TOKEN_KEY) : null;
};

export const removeAuthToken = () => {
  localStorage.removeItem(JWT_TOKEN_KEY);
};
