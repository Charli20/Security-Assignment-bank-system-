import { Link, useNavigate } from "react-router-dom";
import { logout } from "../services/authService";

function CustomerNavbar() {
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <nav className="flex flex-wrap items-center justify-between gap-3 bg-slate-900 px-6 py-4 text-sm text-slate-200 shadow">
      <div className="text-lg font-semibold">Secure Banking System</div>
      <div className="flex flex-wrap gap-4">
        <Link to="/customer/dashboard" className="hover:text-cyan-300">Dashboard</Link>
        <Link to="/customer/accounts" className="hover:text-cyan-300">Accounts</Link>
        <Link to="/customer/transactions" className="hover:text-cyan-300">Transactions</Link>
        <Link to="/customer/cards" className="hover:text-cyan-300">Cards</Link>
        <Link to="/customer/profile" className="hover:text-cyan-300">Profile</Link>
      </div>
      <button onClick={handleLogout} className="rounded bg-rose-600 px-3 py-2 hover:bg-rose-700">
        Logout
      </button>
    </nav>
  );
}

export default CustomerNavbar;
