import { Link, useNavigate } from "react-router-dom";
import { logout } from "../services/authService";

function AdminNavbar() {
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <nav className="flex flex-wrap items-center justify-between gap-3 bg-slate-900 px-6 py-4 text-sm text-slate-200 shadow">
      <div className="text-lg font-semibold">Admin Console</div>
      <div className="flex flex-wrap gap-4">
        <Link to="/admin/dashboard" className="hover:text-cyan-300">Dashboard</Link>
        <Link to="/admin/users" className="hover:text-cyan-300">Users</Link>
        <Link to="/admin/transactions" className="hover:text-cyan-300">Transactions</Link>
        <Link to="/admin/fraud" className="hover:text-cyan-300">Fraud Alerts</Link>
        <Link to="/admin/logs" className="hover:text-cyan-300">Security Logs</Link>
      </div>
      <button onClick={handleLogout} className="rounded bg-rose-600 px-3 py-2 hover:bg-rose-700">
        Logout
      </button>
    </nav>
  );
}

export default AdminNavbar;
