import { useState } from "react";
import { registerUser, verifyRegisterOtp } from "../services/authService";

function RegisterModal({ open, onClose }) {
  const [form, setForm] = useState({ username: "", email: "", password: "", phone: "" });
  const [otp, setOtp] = useState("");
  const [otpStep, setOtpStep] = useState(false);
  const [message, setMessage] = useState("");

  if (!open) return null;

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const data = await registerUser(form);
      if (data.requires_otp) {
        setOtpStep(true);
        setMessage(data.message || "OTP sent. Check the backend terminal.");
        return;
      }
      setMessage(data.message || "Registered successfully");
      setForm({ username: "", email: "", password: "", phone: "" });
    } catch (error) {
      setMessage(error.response?.data?.detail || "Registration failed");
    }
  };

  const handleVerifyOtp = async (e) => {
    e.preventDefault();
    try {
      const data = await verifyRegisterOtp(form.email, otp);
      setMessage(data.message || "Registered successfully");
      setOtpStep(false);
      setOtp("");
      setForm({ username: "", email: "", password: "", phone: "" });
    } catch (error) {
      setMessage(error.response?.data?.detail || "OTP verification failed");
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 px-4">
      <div className="w-full max-w-md rounded-2xl border border-slate-700 bg-slate-900 p-6 text-slate-100 shadow-2xl">
        <h2 className="text-2xl font-semibold">Create Account</h2>
        <p className="mt-2 text-sm text-slate-400">
          Registration requires OTP verification. The OTP is printed in the backend terminal.
        </p>

        {!otpStep ? (
          <form onSubmit={handleSubmit} className="mt-4 space-y-3">
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="Username" value={form.username} onChange={(e) => setForm({ ...form, username: e.target.value })} />
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="Email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} />
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="Password" type="password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} />
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="Phone" value={form.phone} onChange={(e) => setForm({ ...form, phone: e.target.value })} />
            <button className="w-full rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Send OTP</button>
          </form>
        ) : (
          <form onSubmit={handleVerifyOtp} className="mt-4 space-y-3">
            <p className="text-sm text-cyan-300">Enter the OTP sent to {form.email}</p>
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="6-digit OTP" value={otp} onChange={(e) => setOtp(e.target.value)} />
            <button className="w-full rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Verify OTP & Create Account</button>
            <button className="w-full text-sm text-slate-400 underline" type="button" onClick={() => setOtpStep(false)}>Back</button>
          </form>
        )}

        {message && <p className="mt-3 text-sm text-cyan-300">{message}</p>}
        <button className="mt-4 text-sm text-slate-400" onClick={onClose} type="button">Close</button>
      </div>
    </div>
  );
}

export default RegisterModal;
