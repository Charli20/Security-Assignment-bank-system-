import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { loginUser, verifyLoginOtp, saveAuthData } from "../services/authService";
import RegisterModal from "../components/RegisterModal";
import video from "../assets/video1.mp4";

function Login() {
  const navigate = useNavigate();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [otp, setOtp] = useState("");
  const [email, setEmail] = useState("");
  const [otpStep, setOtpStep] = useState(false);
  const [error, setError] = useState("");
  const [info, setInfo] = useState("");
  const [showRegister, setShowRegister] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setError("");
    setInfo("");

    try {
      const data = await loginUser(username, password);
      if (data.requires_otp) {
        setEmail(data.email);
        setOtpStep(true);
        setInfo(data.message || "OTP sent. Check the backend terminal for the code.");
        return;
      }

      saveAuthData(data);
      navigate(data.role === "admin" ? "/admin" : "/customer");
    } catch (err) {
      setError(err.response?.data?.detail || "Invalid username or password");
    }
  };

  const handleVerifyOtp = async (e) => {
    e.preventDefault();
    setError("");
    setInfo("");

    try {
      const data = await verifyLoginOtp(email, otp);
      saveAuthData(data);
      navigate(data.role === "admin" ? "/admin" : "/customer");
    } catch (err) {
      setError(err.response?.data?.detail || "Invalid OTP");
    }
  };

  return (
    <div className="relative flex min-h-screen w-screen items-center justify-center overflow-hidden">
      <video src={video} autoPlay loop muted className="absolute h-full w-full object-cover" />
      <div className="absolute inset-0 bg-black/60" />

      <div className="relative z-10 w-full max-w-md px-4">
        <div className="rounded-2xl border border-white/20 bg-white/10 p-8 shadow-2xl backdrop-blur-lg">
          <h1 className="mb-8 text-center text-4xl font-bold text-white">Secure Banking System</h1>
          <p className="mb-6 text-center text-sm text-slate-200">
            Login requires OTP verification. The OTP is printed in the backend terminal for demo purposes.
          </p>

          {!otpStep ? (
            <form onSubmit={handleLogin} className="space-y-4">
              <input
                className="w-full rounded-lg bg-white p-3 text-slate-900 outline-none"
                placeholder="Username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
              />
              <input
                type="password"
                className="w-full rounded-lg bg-white p-3 text-slate-900 outline-none"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
              {error && <p className="text-center text-sm text-red-300">{error}</p>}
              <button
                type="submit"
                className="w-full rounded-lg bg-blue-600 px-4 py-3 font-semibold text-white transition hover:bg-blue-700"
              >
                Login
              </button>
            </form>
          ) : (
            <form onSubmit={handleVerifyOtp} className="space-y-4">
              <p className="text-center text-sm text-cyan-200">OTP sent to {email}</p>
              <input
                className="w-full rounded-lg bg-white p-3 text-slate-900 outline-none"
                placeholder="Enter 6-digit OTP"
                value={otp}
                onChange={(e) => setOtp(e.target.value)}
              />
              {info && <p className="text-center text-sm text-cyan-200">{info}</p>}
              {error && <p className="text-center text-sm text-red-300">{error}</p>}
              <button
                type="submit"
                className="w-full rounded-lg bg-blue-600 px-4 py-3 font-semibold text-white transition hover:bg-blue-700"
              >
                Verify OTP
              </button>
              <button
                type="button"
                className="w-full text-sm text-slate-300 underline"
                onClick={() => {
                  setOtpStep(false);
                  setOtp("");
                  setEmail("");
                }}
              >
                Back to login
              </button>
            </form>
          )}

          <button
            type="button"
            className="mt-4 w-full rounded-lg border border-cyan-500 px-4 py-3 font-semibold text-cyan-200 transition hover:bg-cyan-500/10"
            onClick={() => setShowRegister(true)}
          >
            Create New Customer Account
          </button>
        </div>
      </div>

      <RegisterModal open={showRegister} onClose={() => setShowRegister(false)} />
    </div>
  );
}

export default Login;
