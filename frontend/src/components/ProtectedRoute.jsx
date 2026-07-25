import { Navigate, Outlet } from "react-router-dom";
import { getRole, getToken } from "../utils/auth";

function ProtectedRoute({ allowedRole }) {
  const token = getToken();
  const role = getRole();

  if (!token) {
    return <Navigate to="/" replace />;
  }

  if (allowedRole && role !== allowedRole) {
    return <Navigate to={role === "admin" ? "/admin" : "/customer"} replace />;
  }

  return <Outlet />;
}

export default ProtectedRoute;
