import { useState } from "react";
import CustomerNavbar from "../components/CustomerNavbar";
import { createCard } from "../services/cardService";

function CustomerCardForm() {
  const [form, setForm] = useState({ account_id: "", pin: "", expiry: "" });
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await createCard({
        account_id: Number(form.account_id),
        pin: form.pin,
        expiry: form.expiry
      });
      setMessage(response.data?.message || "Card created");
    } catch (error) {
      setMessage(error.response?.data?.detail || "Unable to create card");
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <CustomerNavbar />
      <div className="mx-auto max-w-4xl px-6 py-10">
        <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
          <h1 className="text-2xl font-semibold">Create Card</h1>
          <p className="mt-2 text-slate-400">This issues an encrypted debit card record through the backend service.</p>
          <form onSubmit={handleSubmit} className="mt-6 space-y-4">
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="Account ID" value={form.account_id} onChange={(e) => setForm({ ...form, account_id: e.target.value })} />
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="PIN" value={form.pin} onChange={(e) => setForm({ ...form, pin: e.target.value })} />
            <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="Expiry (MM/YY)" value={form.expiry} onChange={(e) => setForm({ ...form, expiry: e.target.value })} />
            <button className="rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Create Card</button>
          </form>
          {message && <p className="mt-4 text-cyan-300">{message}</p>}
        </div>
      </div>
    </div>
  );
}

export default CustomerCardForm;