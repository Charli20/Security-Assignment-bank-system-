import api from "./api";

export const loginUser = async (username, password) => {
  const response = await api.post("/auth/login", null, {
    params: { username, password },
  });
  return response.data;
};

export const verifyLoginOtp = async (email, otp) => {
  const response = await api.post("/auth/verify-otp", null, {
    params: { email, otp },
  });
  return response.data;
};

export const registerUser = async (payload) => {
  const response = await api.post("/auth/register", null, {
    params: payload,
  });
  return response.data;
};

export const verifyRegisterOtp = async (email, otp) => {
  const response = await api.post("/auth/register/verify", null, {
    params: { email, otp },
  });
  return response.data;
};

export const saveAuthData = (data) => {
  localStorage.setItem("token", data.access_token || data.token || "");
  localStorage.setItem("role", data.role || "customer");
  localStorage.setItem("customer_id", data.customer_id || "");
};

export const logout = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("role");
  localStorage.removeItem("customer_id");
};

export const getToken = () => localStorage.getItem("token");
export const getRole = () => localStorage.getItem("role");
