import { Navigate, Route, Routes } from "react-router-dom";
import Login from "./pages/Login";
import ProtectedRoute from "./components/ProtectedRoute";
import CustomerDashboard from "./pages/CustomerDashboard";
import Accounts from "./pages/CustomerAccounts";
import Transactions from "./pages/CustomerTransactions";
import Cards from "./pages/CustomerCards";
import Profile from "./pages/CustomerProfile";
import AdminDashboard from "./pages/AdminDashboard";
import Users from "./pages/AdminUsers";
import AdminTransactions from "./pages/AdminTransactions";
import FraudAlerts from "./pages/AdminFraudAlerts";
import Logs from "./pages/AdminSecurityLogs";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Login />} />

      <Route element={<ProtectedRoute allowedRole="customer" />}>
        <Route path="/customer" element={<Navigate to="/customer/dashboard" replace />} />
        <Route path="/customer/dashboard" element={<CustomerDashboard />} />
        <Route path="/customer/accounts" element={<Accounts />} />
        <Route path="/customer/transactions" element={<Transactions />} />
        <Route path="/customer/cards" element={<Cards />} />
        <Route path="/customer/profile" element={<Profile />} />
      </Route>

      <Route element={<ProtectedRoute allowedRole="admin" />}>
        <Route path="/admin" element={<Navigate to="/admin/dashboard" replace />} />
        <Route path="/admin/dashboard" element={<AdminDashboard />} />
        <Route path="/admin/users" element={<Users />} />
        <Route path="/admin/transactions" element={<AdminTransactions />} />
        <Route path="/admin/fraud" element={<FraudAlerts />} />
        <Route path="/admin/logs" element={<Logs />} />
      </Route>
    </Routes>
  );
}

export default App;