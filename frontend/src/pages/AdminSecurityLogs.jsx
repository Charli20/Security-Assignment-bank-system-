import { useEffect, useState } from "react";
import AdminNavbar from "../components/AdminNavbar";
import {
  getAdminAuditLogs,
  getAdminLoginHistory,
  getAdminSecurityLogs,
} from "../services/adminService";

function AdminSecurityLogs() {
  const [loginHistory, setLoginHistory] = useState([]);
  const [auditLogs, setAuditLogs] = useState([]);
  const [securityLog, setSecurityLog] = useState([]);
  const [accessLog, setAccessLog] = useState([]);
  const [wafDemoUrls, setWafDemoUrls] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const load = async () => {
      try {
        const [historyRes, auditRes, securityRes] = await Promise.all([
          getAdminLoginHistory(),
          getAdminAuditLogs(),
          getAdminSecurityLogs(),
        ]);
        setLoginHistory(historyRes.data.login_history || []);
        setAuditLogs(auditRes.data.audit_logs || []);
        setSecurityLog(securityRes.data.security_log || []);
        setAccessLog(securityRes.data.access_log || []);
        setWafDemoUrls(securityRes.data.waf_demo_urls || []);
      } catch (err) {
        setError("Could not load security logs. Make sure you are logged in as admin.");
      }
    };
    load();
  }, []);

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <AdminNavbar />
      <div className="mx-auto max-w-6xl space-y-6 px-6 py-10">
        {error && <p className="text-red-300">{error}</p>}

        <section className="rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-2xl">
          <h1 className="text-2xl font-semibold">WAF & Firewall Demo</h1>
          <p className="mt-2 text-slate-400">
            WAF blocks malicious URL patterns. Firewall blocks known bad IPs. Both write to security.log.
          </p>
          <div className="mt-4 rounded-xl border border-slate-700 bg-slate-800 p-4 text-sm">
            <p className="font-semibold text-cyan-300">Try these URLs in a browser or curl (backend must be running):</p>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-slate-300">
              {wafDemoUrls.map((url) => (
                <li key={url}><code>{url}</code> → expect 403 WAF block</li>
              ))}
            </ul>
            <p className="mt-3 text-slate-400">Or run: <code>python security_tests/test_waf.py</code></p>
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-2xl">
          <h2 className="text-xl font-semibold">Security Log (WAF / Firewall / IDS)</h2>
          <pre className="mt-4 max-h-64 overflow-auto rounded-xl bg-slate-950 p-4 text-xs text-amber-200">
            {securityLog.length ? securityLog.join("\n") : "No security events yet."}
          </pre>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-2xl">
          <h2 className="text-xl font-semibold">Access Log</h2>
          <pre className="mt-4 max-h-64 overflow-auto rounded-xl bg-slate-950 p-4 text-xs text-slate-300">
            {accessLog.length ? accessLog.join("\n") : "No access log entries yet."}
          </pre>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-2xl">
          <h2 className="text-xl font-semibold">Login History (PostgreSQL)</h2>
          <div className="mt-4 overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead className="text-left text-slate-400">
                <tr>
                  <th className="p-2">ID</th>
                  <th className="p-2">Customer</th>
                  <th className="p-2">IP</th>
                  <th className="p-2">Status</th>
                  <th className="p-2">Time</th>
                </tr>
              </thead>
              <tbody>
                {loginHistory.map((row) => (
                  <tr key={row.id} className="border-t border-slate-800">
                    <td className="p-2">{row.id}</td>
                    <td className="p-2">{row.customer_id ?? "—"}</td>
                    <td className="p-2">{row.ip_address}</td>
                    <td className="p-2">{row.status}</td>
                    <td className="p-2">{row.login_time}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-2xl">
          <h2 className="text-xl font-semibold">Audit Logs (PostgreSQL)</h2>
          <div className="mt-4 overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead className="text-left text-slate-400">
                <tr>
                  <th className="p-2">ID</th>
                  <th className="p-2">Action</th>
                  <th className="p-2">Username</th>
                  <th className="p-2">Time</th>
                </tr>
              </thead>
              <tbody>
                {auditLogs.map((row) => (
                  <tr key={row.id} className="border-t border-slate-800">
                    <td className="p-2">{row.id}</td>
                    <td className="p-2">{row.action}</td>
                    <td className="p-2">{row.username}</td>
                    <td className="p-2">{row.log_time}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </div>
  );
}

export default AdminSecurityLogs;
