import React, { useEffect, useState } from "react";
import API from "../services/api";
import { useParams } from "react-router-dom";

function Payment() {
  const { id } = useParams();

  const [amount, setAmount] = useState(0);
  const [method, setMethod] = useState("UPI");
  const [loading, setLoading] = useState(false);

  // 🔥 Auto-fetch invoice amount (VERY IMPORTANT)
  useEffect(() => {
    API.get(`/invoices/${id}`)
      .then((res) => {
        setAmount(res.data.total_amount);
      })
      .catch((err) => {
        console.log("Invoice fetch error:", err.response?.data);
      });
  }, [id]);

  const pay = async () => {
    try {
      setLoading(true);

      const payload = {
        amount: Number(amount),
        payment_method: method,
      };

      console.log("PAYLOAD SENT:", payload);

      const res = await API.post(`/payments/pay/${id}`, payload);

      console.log("PAYMENT RESPONSE:", res.data);

      alert("Payment Successful 🎉");

    } catch (err) {
      console.log("PAYMENT ERROR:", err.response?.data);

      alert(err.response?.data?.detail || "Payment Failed ❌");

    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Payment</h2>

      {/* Invoice Amount (LOCKED) */}
      <input
        value={amount}
        disabled
        style={{ background: "#eee" }}
      />

      {/* Payment Method */}
      <select
        value={method}
        onChange={(e) => setMethod(e.target.value)}
      >
        <option value="UPI">UPI</option>
        <option value="Card">Card</option>
        <option value="Wallet">Wallet</option>
      </select>

      {/* Pay Button */}
      <button onClick={pay} disabled={loading}>
        {loading ? "Processing..." : "Pay Now"}
      </button>
    </div>
  );
}

export default Payment;