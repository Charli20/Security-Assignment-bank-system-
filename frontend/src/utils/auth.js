export const getToken = () => localStorage.getItem("token");

export const getRole = () => localStorage.getItem("role");

export const isAuthenticated = () => Boolean(getToken());

export const saveAuthData = (data) => {
  localStorage.setItem("token", data.access_token || data.token || "");
  localStorage.setItem("role", data.role || "customer");
  localStorage.setItem("customer_id", data.customer_id || "");
};

export const clearAuthData = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("role");
  localStorage.removeItem("customer_id");
};
